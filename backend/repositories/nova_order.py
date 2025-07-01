from typing import Optional
import uuid

from sqlalchemy import select, insert

from backend.utils.repository import SQLAlchemyRepository
from backend.models.nova_order import NovaOrder


class NovaOrderRepository(SQLAlchemyRepository):
    model = NovaOrder
    
    async def select_one_by_delivery_id(self, delivery_id: uuid.UUID) -> Optional[NovaOrder]:
        return await self.select_one("deliveryId", delivery_id)

