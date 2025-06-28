from typing import Optional

from backend.utils.client import http_session
from backend.utils.repository import Repository
from backend.services.shipping import ShippingService
from backend.clients.nova import NOVAClient
from backend.utils.nova import NOVAUtil
from backend.schemas.nova.nova import Locality, Point, OrderPriceBody, OrderPricePublic
from backend.schemas.enums.shipping import Company


class NOVAService(ShippingService):
    def __init__(
        self,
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
    
    
    @http_session
    async def create_order(self):
        pass
