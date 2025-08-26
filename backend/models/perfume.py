from enum import Enum as stdEnum
import uuid

from sqlalchemy import String, Enum as saEnum, ForeignKey, ARRAY, String, Float
from sqlalchemy.orm import Mapped, mapped_column

from backend.models.product_base import ProductBase, ProductsMethods
from backend.api.dependencies.db import Session_dp
from backend.databases.redis_manager import redis_manager


class Perfume(ProductsMethods, ProductBase):
    id: Mapped[uuid.UUID] = mapped_column(ForeignKey('productbases.id'), primary_key=True)

    volume: Mapped[list[float]] = mapped_column(ARRAY(Float))
    description: Mapped[str] = mapped_column()

    first_notes: Mapped[list[str]] = mapped_column(ARRAY(String))
    perfume_heart: Mapped[list[str]] = mapped_column(ARRAY(String))
    last_notes: Mapped[list[str]] = mapped_column(ARRAY(String))

    sex: Mapped[list[str]] = mapped_column(ARRAY(String))

    nature_of_the_aroma: Mapped[list[str]] = mapped_column(ARRAY(String))

    __mapper_args__ = {
        'polymorphic_identity': 'perfume'
    }
