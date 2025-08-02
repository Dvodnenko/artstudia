from enum import Enum as stdEnum
import uuid

from sqlalchemy import String, Enum as saEnum, Integer, ForeignKey, select, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.models.base import PGBase
# from backend.api.dependencies.db import Session_dp
# from .painting import Painting


class OrderItem(PGBase):
    # def __tablename__():
    #     pass
    
    __tablename__ = 'order_items'
    
    orderId: Mapped[uuid.UUID] = mapped_column(ForeignKey("orders.id"), nullable=False)
    
    title: Mapped[str] = mapped_column(String(100), nullable=False)
    itemPrice: Mapped[float] = mapped_column(Float, nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    totalPrice: Mapped[float] = mapped_column(Float, nullable=False)
    weight: Mapped[float] = mapped_column(Float, nullable=False)
    totalWeight: Mapped[float] = mapped_column(Float, nullable=False)
    
    order: Mapped["Order"] = relationship(
        "Order", back_populates="items", uselist=False
    )
    
    
    # product_title: Mapped[str] = mapped_column()
    # product_description: Mapped[str] = mapped_column()
    # product_price: Mapped[int] = mapped_column()
    # quantity: Mapped[int] = mapped_column()

    # product_id: Mapped[uuid.UUID] = mapped_column(ForeignKey('paintings.id'))
    # order_id: Mapped[uuid.UUID] = mapped_column(ForeignKey('orders.id'))

    # product = relationship('Painting')
    # order: Mapped['Order'] = relationship('Order', back_populates='order_items', lazy='joined')


    # @classmethod
    # async def create(cls, session: Session_dp, product_id, quantity, order):
    #     painting = await session.execute(select(Painting).where(Painting.id == product_id))
    #     painting = painting.scalars().one()

    #     new = OrderItem(
    #         product_price=painting.price,
    #         quantity=quantity,
    #         product_id=product_id,
    #         order_id=order.id,
    #         product=painting,
    #         order=order,
    #         product_title=painting.title,
    #         product_description=painting.description
    #     )

    #     session.add(new)
    #     await session.commit()

    #     return painting.title

