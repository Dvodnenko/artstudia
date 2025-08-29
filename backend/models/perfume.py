from enum import Enum as stdEnum
import uuid

from sqlalchemy import Enum as SQLEnum
from sqlalchemy import String, Enum as saEnum, ForeignKey, ARRAY, String, Float
from sqlalchemy.orm import Mapped, mapped_column

from backend.models.product_base import ProductBase, ProductsMethods
from backend.api.dependencies.db import Session_dp
from backend.databases.redis_manager import redis_manager
from backend.schemas.enums.perfume import VolumeMl, FirstNote, HeartNote, LastNote, Sex, NatureOfTheAroma


class Perfume(ProductsMethods, ProductBase):
    id: Mapped[uuid.UUID] = mapped_column(ForeignKey('productbases.id'), primary_key=True)

    volume: Mapped[list[VolumeMl]] = mapped_column(ARRAY(SQLEnum(VolumeMl, native_enum=False)))
    description: Mapped[str] = mapped_column()

    first_notes: Mapped[list[FirstNote]] = mapped_column(ARRAY(SQLEnum(FirstNote, native_enum=False)))
    perfume_heart: Mapped[list[HeartNote]] = mapped_column(ARRAY(SQLEnum(HeartNote, native_enum=False)))
    last_notes: Mapped[list[LastNote]] = mapped_column(ARRAY(SQLEnum(LastNote, native_enum=False)))

    sex: Mapped[list[Sex]] = mapped_column(ARRAY(SQLEnum(Sex, native_enum=False)))

    nature_of_the_aroma: Mapped[list[NatureOfTheAroma]] = mapped_column(ARRAY(SQLEnum(NatureOfTheAroma, native_enum=False)))

    __mapper_args__ = {
        'polymorphic_identity': 'perfume'
    }
