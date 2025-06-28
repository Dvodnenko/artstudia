from typing import Optional

from sqlalchemy import select, insert

from backend.utils.repository import SQLAlchemyRepository
from backend.models.order_item import OrderItem


class OrderItemRepository(SQLAlchemyRepository):
    model = OrderItem
