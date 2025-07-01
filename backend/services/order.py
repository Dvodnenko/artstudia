from typing import Optional
import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from backend.utils.service import Service
from backend.utils.repository import Repository
from backend.schemas.order.order import OrderPublic, OrderItemsPublic, UpdatedOrdersPublic, OrderItemPublic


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
        
    async def get_order(self, id: uuid.UUID) -> Optional[OrderPublic]:
        data = await self.order_repo(self.session).select_one_by_id(id)
        if not data:
            return None
        delivery_company_data = await self.delivery_company_repo(self.session).select_one_by_id(data.deliveryCompanyId)
        return data, delivery_company_data.prefix
    
    async def get_order_items(self, id: uuid.UUID, page: Optional[int] = None) -> Optional[OrderItemsPublic]:
        full_data = await self.order_item_repo(self.session).select_all(page, orderId=id)
        if not full_data[0]:
            return None
        data, total, offset = full_data
        count = len(data)
        next = False
        if page is not None:
            next = (page * offset) < total
        clean_data = [OrderItemPublic.model_validate(item, from_attributes=True) for item in data]
        d = {
            "data": clean_data,
            "page": page,
            "count": count,
            "hasNext": next,
            "total": total
        }
        return d
    
    async def update_orders(self) -> UpdatedOrdersPublic:
        pass
