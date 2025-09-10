from typing import Optional, Union
import uuid

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update

from backend.utils.client import http_session
from backend.utils.repository import Repository
from backend.services.shipping import ShippingService
from backend.clients.nova import NOVAClient
from backend.utils.nova import NOVAUtil
from backend.schemas.nova.nova import Locality, Point, OrderPriceBody, OrderPricePublic, OrderPublic, OrderTrackPublic, OrderBody
from backend.schemas.enums.shipping import Company
from backend.utils.repository import transaction
from backend.config import settings
from backend.models.order import Order
from backend.models.product_base import ProductBase


class NOVAService(ShippingService):
    def __init__(
        self,
        session: AsyncSession,
        order_repo: Repository,
        order_item_repo: Repository,
        nova_order_repo: Repository,
        delivery_company_repo: Repository
    ):
        super().__init__(
            company=Company.NOVA,
            client=NOVAClient,
            util=NOVAUtil
        )
        self.session = session
        self.order_repo = order_repo
        self.order_item_repo = order_item_repo
        self.nova_order_repo = nova_order_repo
        self.delivery_company_repo = delivery_company_repo
    
    @http_session
    async def get_all_localities(self) -> Optional[list[Locality]]:
        data = []
        for page in range(1, 72):
            d = await self.client.fetch_localities(page)
            data_len = len(d.get('data'))
            if not data_len:
                while True:
                    d = await self.client.fetch_localities(page)
                    data_len = len(d.get('data'))
                    if data_len:
                        break
            if d:
                clean_data = self.util.process_locality_data(d)
                data.extend(clean_data)
                continue
            return None
        return data
    
    @http_session
    async def get_all_points(self) -> Optional[list[Point]]:
        data = []
        for page in range(1, 84):
            d = await self.client.fetch_points(page)
            data_len = len(d.get('data'))
            if not data_len:
                while True:
                    d = await self.client.fetch_points(page)
                    data_len = len(d.get('data'))
                    if data_len:
                        break
            if d:
                clean_data = self.util.process_point_data(d)
                data.extend(clean_data)
                continue
            return None
        return data
    
    
    @http_session
    async def check_order_price(self, body: Union[OrderBody, OrderPriceBody]) -> Optional[OrderPricePublic]:
        data = await self.client.check_price(
            city_recipient_ref=body.cityRecipient,
            weight=body.weight,
            cost=body.cost
        )
        if data is None or not data.get("success"):
            return None
        data = data.get("data")[0]
        cost = data.get("Cost")
        cost_redelivery = data.get("CostRedelivery")
        return int(cost), int(cost_redelivery)
    
    async def get_order(self, delivery_id: uuid.UUID) -> Optional[OrderPublic]:
        data = await self.nova_order_repo(self.session).select_one_by_id(delivery_id)
        return data
        
    @http_session
    async def track_ttn(self, ttn: int) -> Optional[OrderTrackPublic]:
        data = await self.client.track_ttn(ttn)
        if not data.get("success"): 
            return None
        data = data.get("data")[0]
        # print("CLEAR_DATA", data)
        nova_status = data.get("Status")
        # print("NOVA_STATUS", nova_status)
        nova_status_code = data.get("StatusCode")
        # print("NOVA_STATUS_COD", nova_status_code) # DEVELOPMENT
        status = self.util.status.get(nova_status_code)
        # print("STATUS", status)
        data = {
            "ttn": ttn,
            "status": status,
            "novaStatus": nova_status,
            "novaStatusCode": nova_status_code
        }
        # print("FINAL_DATA", data)
        return data  
        
    @http_session
    @transaction
    async def create_order(
        self,
        body: OrderBody
        ) -> Optional[OrderPublic]:
        try:
            product_id = body.productId
            product = await self.session.execute(select(ProductBase).where(id=product_id))
            if not product:
                return None
            for item in body.items:  
                quantity = item.quantity
            if product.available < quantity:
                return None
            recipient_counterparty_data = await self.client.create_counterparty(
                body.recipientFirstName,
                body.recipientLastName,
                body.recipientPhone,
                body.cityRecipient
            )
            if not recipient_counterparty_data.get("success"):
                return None
            recipient_counterparty_data = recipient_counterparty_data.get("data")[0]
            recipient_counterparty_ref = recipient_counterparty_data.get("Ref")
            recipient_contact_ref = recipient_counterparty_data["ContactPerson"]["data"][0]["Ref"]
            data = await self.client.create_order(
                weight=body.weight,
                description=body.description,
                cost=body.cost,
                city_recipient=body.cityRecipient,
                recipient=recipient_counterparty_ref,
                recipient_address=body.recipientAddress,
                contact_recipient=recipient_contact_ref,
                recipient_phone=body.recipientPhone,
                redelivery_string=body.redeliveryString
            )
            if not data.get("success"):
                return None
            ttn = data.get("data")[0]["IntDocNumber"]
            shipping_price, cost_redelivery = await self.check_order_price(body)
            delivery_company_obj = await self.delivery_company_repo(self.session).select_one_by_prefix(Company.NOVA)
            delivery_id = await self.nova_order_repo(self.session).create_one(
                shippingPrice=shipping_price,
                deliveryCompanyId = delivery_company_obj.id,
                ttn=int(ttn),
                weight=body.weight,
                description=body.description,
                cost=body.cost,
                citySender=settings.NOVA_CITY_SENDER,
                sender=settings.NOVA_SENDER_COUNTERPARTY_REF,
                senderAddress=settings.NOVA_SENDER_ADDRESS,
                contactSender=settings.NOVA_SENDER_CONTACT_REF,
                senderPhone=settings.NOVA_PHONE_NUMBER,
                cityRecipient=body.cityRecipient,
                recipient=recipient_counterparty_ref,
                recipientAddress=body.recipientAddress,
                contactRecipient=recipient_contact_ref,
                recipientPhone=body.recipientPhone,
                redeliveryString=body.redeliveryString,
                recipientBankCard=settings.NOVA_BANK_CARD,
                recipientFirstName=body.recipientFirstName,
                recipientLastName=body.recipientLastName,
                costRedelivery=cost_redelivery,
                profit=body.cost - cost_redelivery
            )
            order_id = await self.order_repo(self.session).create_one(
                price=body.cost,
                deliveryCompanyId=delivery_company_obj.id,
                deliveryId=delivery_id,
            )
            await self.nova_order_repo(self.session).update_one(orderId=order_id)
            for item in body.items:
                await self.order_item_repo(self.session).create_one(
                    orderId=order_id, 
                    totalPrice=item.itemPrice * item.quantity,
                    totalWeight=item.weight * item.quantity,
                    **item.model_dump()
                    )
            await self.session.execute(update(ProductBase).values(available=product.available - quantity))
            data = await self.nova_order_repo(self.session).select_one_by_id(delivery_id)
            return data
        except Exception as e:
            # print(str(e))
            return None
    
    @http_session
    @transaction
    async def update_statuses(self, orders: list[Order]) -> int:
        update_statuses_count = 0
        nova_delivery_company_id = await self.delivery_company_repo(self.session).select_one_by_prefix(Company.NOVA)
        for order in orders["data"]:
            if order.deliveryCompanyId == nova_delivery_company_id.id:
                # print("POCO")
                delivery_obj = await self.nova_order_repo(self.session).select_one_by_delivery_id(order.deliveryId)
                status_data = await self.track_ttn(delivery_obj.ttn)
                status = status_data["status"]
                if status is None:
                    print("STATUS-NONE", status)
                    continue
                if status != order.status:
                    # print("SSS", status.value)
                    # print("RRR", order.status)
                    await self.order_repo(self.session).update_one(id=order.id ,status=status)
                    update_statuses_count += 1
        return update_statuses_count
    