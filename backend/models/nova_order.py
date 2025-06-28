import uuid

from sqlalchemy import Enum as SQLEnum, ForeignKey, Integer, String, Float
from sqlalchemy.orm import Mapped, mapped_column

from backend.models.base import PGBase
from backend.schemas.enums.nova import PayerType, CargoType, ServiceType, PaymentMethod, NewAddress


class NovaOrder(PGBase):
    # def __tablename__():
    #     pass
    
    __tablename__ = "nova_orders"

    order_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("orders.id", ondelete="CASCADE"), nullable=False)
    shippingPrice: Mapped[int] = mapped_column(Integer, nullable=False)
    
    newAddress: Mapped[NewAddress] = mapped_column(SQLEnum(NewAddress, name="nova_new_address", native_enum=False), default=NewAddress.one)
    payerType: Mapped[PayerType] = mapped_column(SQLEnum(PayerType, name="nova_payment_type", native_enum=False), nullable=False)
    paymentMethod: Mapped[PaymentMethod] = mapped_column(SQLEnum(PaymentMethod, name="nova_payment_method", native_enum=False), default=PaymentMethod.Cash)
    cargoType: Mapped[CargoType] = mapped_column(SQLEnum(CargoType, name="nova_cargo_type", native_enum=False), nullable=False)
    volumeGeneral: Mapped[str] = mapped_column(String(10), nullable=False)
    weight: Mapped[str] = mapped_column(String(20), nullable=False)
    serviceType: Mapped[ServiceType] = mapped_column(SQLEnum(ServiceType, name="nova_service_type", native_enum=False), nullable=False)
    seatsAmount: Mapped[str] = mapped_column(String(20), nullable=False)
    description: Mapped[str] = mapped_column(String(100), nullable=False)
    cost: Mapped[str] = mapped_column(String(40), nullable=False)
    citySender: Mapped[uuid.UUID] = mapped_column(nullable=False)
    senderAddress: Mapped[uuid.UUID] = mapped_column(nullable=False)
    contactSender: Mapped[uuid.UUID] = mapped_column(nullable=False)
    senderPhone: Mapped[str] = mapped_column(String(60), nullable=False)
    cityRecipient: Mapped[uuid.UUID] = mapped_column(nullable=False)
    recipient: Mapped[uuid.UUID] = mapped_column(nullable=False)
    recipientAddress: Mapped[uuid.UUID] = mapped_column(nullable=False)
    contactRecipient: Mapped[uuid.UUID] = mapped_column(nullable=False)
    recipientPhone: Mapped[str] = mapped_column(String(60), nullable=False)
    cargoType: Mapped[str] = mapped_column(String(100), default="Money")
    redeliveryString: Mapped[int] = mapped_column(Integer, nullable=False)
    recipientBankCard: Mapped[str] = mapped_column(String(100), nullable=False)
    costRedelivery: Mapped[int] = mapped_column(Integer, nullable=False)
    profit: Mapped[int] = mapped_column(Integer, nullable=False)
