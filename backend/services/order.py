from typing import Optional
import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from backend.utils.service import Service
from backend.utils.repository import Repository
from backend.schemas.order.order import OrderPublic, OrderItemPublic, UpdatedOrdersPublic


class OrderService(Service):
    def __init__(
        self, 
        session: AsyncSession, 
        order_repo: Repository,
        order_item_repo: Repository
        ):
        self.session = session
        self.order_repo = order_repo
        self.order_item_repo = order_item_repo
        
    async def get_order(self, id: uuid.UUID) -> Optional[OrderPublic]:
        data = await self.order_repo(self.session).select_one_by_id(id)
        return data
    
    async def get_order_item(self, id: uuid.UUID) -> Optional[OrderItemPublic]:
        data = await self.order_repo(self.session).select_one_by_id(id)
        return data
    
    async def update_orders(self) -> UpdatedOrdersPublic:
        pass
