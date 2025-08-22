from datetime import date

from sqlalchemy import Enum as saEnum, Date
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.models.base import PGBase
from backend.schemas import CartStatusEnum


class Cart(PGBase):
    status: Mapped[CartStatusEnum] = mapped_column(saEnum(CartStatusEnum, name='cart_status'), default=CartStatusEnum.forming)
    created_at: Mapped[date] = mapped_column(Date, default=date.today)

    cart_items: Mapped[list["CartItem"]] = relationship(
        back_populates="cart", cascade="all, delete-orphan", lazy="selectin"
    )
