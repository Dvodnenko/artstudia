from typing import Optional

from sqlalchemy import select, insert

from backend.utils.repository import SQLAlchemyRepository
from backend.models.order import Order


class OrderRepository(SQLAlchemyRepository):
    model = Order
