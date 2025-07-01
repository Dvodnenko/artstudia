from sqlalchemy import Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.models.base import PGBase
from backend.schemas.enums.shipping import Company, CompanyPrefix


class DeliveryCompany(PGBase):
    # def __tablename__():
    #     pass
    
    __tablename__ = "delivery_companies"
    
    title: Mapped[Company] = mapped_column(SQLEnum(Company, name="delivery_company_title", native_enum=False), nullable=False)
    prefix: Mapped[CompanyPrefix] = mapped_column(SQLEnum(CompanyPrefix, name="delivery_company_prefix", native_enum=False), nullable=False)
    
    orders: Mapped[list["Order"]] = relationship(
        "Order", back_populates="delivery_company", uselist=True
    )
    nova_orders: Mapped[list["NovaOrder"]] = relationship(
        "NovaOrder", back_populates="delivery_company", uselist=True
    )

