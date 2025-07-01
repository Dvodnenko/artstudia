import uuid

from sqlalchemy import Enum as SQLEnum, ForeignKey, Integer, String, Float, BigInteger
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.models.base import PGBase
from backend.schemas.enums.nova import PayerType, CargoType, ServiceType, PaymentMethod, NewAddress


class NovaOrder(PGBase):
    # def __tablename__():
    #     pass
    
    __tablename__ = "nova_orders"

    orderId: Mapped[uuid.UUID] = mapped_column(ForeignKey("orders.id", ondelete="CASCADE"), nullable=True)
    shippingPrice: Mapped[int] = mapped_column(Integer, nullable=False)
    ttn: Mapped[int] = mapped_column(BigInteger, nullable=False)
    deliveryCompanyId: Mapped[uuid.UUID] = mapped_column(ForeignKey("delivery_companies.id", ondelete="CASCADE"), nullable=False)

    
    newAddress: Mapped[NewAddress] = mapped_column(SQLEnum(NewAddress, name="nova_new_address", native_enum=False), default=NewAddress.one)
    payerType: Mapped[PayerType] = mapped_column(SQLEnum(PayerType, name="nova_payment_type", native_enum=False), default=PayerType.Recipient)
    paymentMethod: Mapped[PaymentMethod] = mapped_column(SQLEnum(PaymentMethod, name="nova_payment_method", native_enum=False), default=PaymentMethod.Cash)
    cargoType: Mapped[CargoType] = mapped_column(SQLEnum(CargoType, name="nova_cargo_type", native_enum=False), default=CargoType.Parcel)
    # volumeGeneral: Mapped[str] = mapped_column(String(10), nullable=False)
    weight: Mapped[float] = mapped_column(Float, nullable=False)
    serviceType: Mapped[ServiceType] = mapped_column(SQLEnum(ServiceType, name="nova_service_type", native_enum=False), default=ServiceType.WarehouseWarehouse)
    seatsAmount: Mapped[str] = mapped_column(String(20), default="1")
    description: Mapped[str] = mapped_column(String(100), nullable=False)
    cost: Mapped[int] = mapped_column(Integer, nullable=False)
    citySender: Mapped[uuid.UUID] = mapped_column(nullable=False)
    sender: Mapped[uuid.UUID] = mapped_column(nullable=False)
    senderAddress: Mapped[uuid.UUID] = mapped_column(nullable=False)
    contactSender: Mapped[uuid.UUID] = mapped_column(nullable=False)
    senderPhone: Mapped[str] = mapped_column(String(60), nullable=False)
    cityRecipient: Mapped[uuid.UUID] = mapped_column(nullable=False)
    recipient: Mapped[uuid.UUID] = mapped_column(nullable=False)
    recipientAddress: Mapped[uuid.UUID] = mapped_column(nullable=False)
    contactRecipient: Mapped[uuid.UUID] = mapped_column(nullable=False)
    recipientPhone: Mapped[str] = mapped_column(String(60), nullable=False)
    cargoTypeBackward: Mapped[str] = mapped_column(String(100), default="Money")
    redeliveryString: Mapped[int] = mapped_column(Integer, nullable=False)
    recipientBankCard: Mapped[str] = mapped_column(String(100), nullable=False)
    recipientFirstName: Mapped[str] = mapped_column(String(100), nullable=False)
    recipientLastName: Mapped[str] = mapped_column(String(100), nullable=False)
    costRedelivery: Mapped[int] = mapped_column(Integer, nullable=False)
    profit: Mapped[int] = mapped_column(Integer, nullable=False)
    
    delivery_company: Mapped["DeliveryCompany"] = relationship(
        "DeliveryCompany", back_populates="nova_orders", uselist=False
    )
