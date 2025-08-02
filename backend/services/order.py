from typing import Optional
import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from backend.utils.service import Service
from backend.utils.repository import Repository
from backend.schemas.order.order import OrdersPublic, OrderPublic, OrderItemsPublic, UpdatedOrdersPublic, OrderItemPublic


class OrderService(Service):
    def __init__(
        self, 
        session: AsyncSession, 
        order_repo: Repository,
        order_item_repo: Repository,
        delivery_company_repo: Repository
        ):
        self.session = session
        self.order_repo = order_repo
        self.order_item_repo = order_item_repo
        self.delivery_company_repo = delivery_company_repo
        
    async def get_orders(self, page: Optional[int] = None) -> OrdersPublic:
        self.pagination_repo = self.order_repo
        data = await self.get_with_pagination(page)
        d = data.get("data")
        prefix_data = []
        for item in d:
            delivery_company_data = await self.delivery_company_repo(self.session).select_one_by_id(item.deliveryCompanyId)
            prefix_data.append(delivery_company_data.prefix)
        return data, prefix_data
        
    async def get_order(self, id: uuid.UUID) -> Optional[OrderPublic]:
        data = await self.order_repo(self.session).select_one_by_id(id)
        if not data:
            return None
        delivery_company_data = await self.delivery_company_repo(self.session).select_one_by_id(data.deliveryCompanyId)
        return data, delivery_company_data.prefix
    
    async def get_order_items(self, orderId: uuid.UUID, page: Optional[int] = None) -> Optional[OrderItemsPublic]:
        self.pagination_repo = self.order_item_repo
        data = await self.get_with_pagination(page, orderId=orderId)
        return data
