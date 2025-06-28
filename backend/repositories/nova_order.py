from typing import Optional

from sqlalchemy import select, insert

from backend.utils.repository import SQLAlchemyRepository
from backend.models.nova_order import NovaOrder


class NovaOrderRepository(SQLAlchemyRepository):
    model = NovaOrder
