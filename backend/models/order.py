# from datetime import date
import uuid

from sqlalchemy import Enum as SQLEnum, Date, Integer, ForeignKey, func, DateTime, Float, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.models.base import PGBase
from backend.schemas.enums.order import Status, Payment
# from backend.schemas import OrderStatusEnum


class Order(PGBase):
    # def __tablename__():
    #     pass
    
    # total_price: Mapped[int] = mapped_column(default=0)
    # status: Mapped[OrderStatusEnum] = mapped_column(saEnum(OrderStatusEnum, name='order_status'), default=OrderStatusEnum.forming)
    
    status: Mapped[Status] = mapped_column(SQLEnum(Status, name="order_status", native_enum=False), default=Status.AwaitingAcceptance)
    # status: Mapped[str] = mapped_column(String(150), default="awaiting acceptance")
    payment: Mapped[Payment] = mapped_column(SQLEnum(Payment, name="order_payment", native_enum=False), default=Payment.COD)
    price: Mapped[int] = mapped_column(Integer, nullable=False)
    
    deliveryCompanyId: Mapped[uuid.UUID] = mapped_column(ForeignKey("delivery_companies.id", ondelete="CASCADE"), nullable=False)
    deliveryId: Mapped[uuid.UUID] = mapped_column(nullable=False)
    
    createdAt: Mapped[DateTime] = mapped_column(DateTime, default=func.now())
    updatedAt: Mapped[DateTime] = mapped_column(DateTime, default=func.now(), onupdate=func.now())
    
    delivery_company: Mapped["DeliveryCompany"] = relationship(
        "DeliveryCompany", back_populates="orders", uselist=False
    )
    items: Mapped[list["OrderItem"]] = relationship(
        "OrderItem", back_populates="order", uselist=True
    )
    

    # order_items: Mapped[list["OrderItem"]] = relationship(
    #     back_populates="order", cascade="all, delete-orphan", lazy="joined"
    # )


    # def update_total_price(self):
    #     total_price = 0

    #     for product in self.order_items:
    #         total_price += product.product_price * product.quantity

    #     self.total_price = total_price

    #     return
