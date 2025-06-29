from typing import Optional
import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from backend.utils.client import http_session
from backend.utils.repository import Repository
from backend.services.shipping import ShippingService
from backend.clients.nova import NOVAClient
from backend.utils.nova import NOVAUtil
from backend.schemas.nova.nova import Locality, Point, OrderPriceBody, OrderPricePublic, OrderPublic, OrderTrackPublic, OrderBody
from backend.schemas.enums.shipping import Company
from backend.config import settings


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
            if d:
                clean_data = self.util.process_locality_data(d)
                data.extend(clean_data)
                continue
            return None
        return data
    
    @http_session
    async def get_all_points(self) -> Optional[list[Point]]:
        data = []
        for page in range(1, 82):
            d = await self.client.fetch_points(page)
            if d:
                clean_data = self.util.process_point_data(d)
                data.extend(clean_data)
                continue
            return None
        return data
    
    
    @http_session
    async def check_order_price(self, body: OrderPriceBody) -> Optional[OrderPricePublic]:
        data = await self.client.check_price(
            city_sender_ref=body.citySenderRef,
            city_recipient_ref=body.cityRecipientRef,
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
    async def track_ttn(self) -> Optional[OrderTrackPublic]:
        pass
    
    @http_session
    async def create_order(
        self,
        body: OrderBody
        ) -> OrderPublic:
        sender_counterparty_data = await self.client.create_counterparty(
            settings.NOVA_FIRST_NAME,
            settings.NOVA_LAST_NAME,
            settings.NOVA_PHONE_NUMBER,
            settings.NOVA_CITY_SENDER
            )
        recipient_counterparty_data = await self.client.create_counterparty(
            body.recipientFirstName,
            body.recipientLastName,
            body.recipientPhone,
            body.cityRecipient
        )
        if not sender_counterparty_data.get("Success") or not recipient_counterparty_data.get("Success"):
            return None
        sender_counterparty_data = sender_counterparty_data.get("data")[0]
        recipient_counterparty_data = recipient_counterparty_data.get("data")[0]
        sender_counterparty_ref = sender_counterparty_data.get("Ref")
        recipient_counterparty_ref = recipient_counterparty_data.get("Ref")
        sender_contact_ref = sender_counterparty_data["ContactPerson"]["data"][0]["Ref"]
        recipient_contact_ref = recipient_counterparty_data["ContactPerson"]["data"][0]["Ref"]
        data = await self.client.create_order(
            weight=body.weight,
            description=body.description,
            cost=body.cost,
            sender=sender_counterparty_ref,
            contact_sender=sender_contact_ref,
            city_recipient=body.cityRecipient,
            recipient=recipient_counterparty_ref,
            recipient_address=body.recipientAddress,
            contact_recipient=recipient_contact_ref,
            recipient_phone=body.recipientPhone,
            redelivery_string=body.redeliveryString
        )
        if not data.get("Success"):
            return None
        
