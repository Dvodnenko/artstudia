from typing import Optional
import uuid

from pydantic import Field, field_validator

from backend.utils.schema import Schema
from backend.schemas.enums.order import Status, Payment
from backend.schemas.enums.shipping import CompanyPrefix
from backend.utils.validation import check_decimal_number


class OrderPublic(Schema):
    status: Status = Field(..., examples=[Status.AwaitingAcceptance])
    payment: Payment = Field(..., examples=[Payment.COD])
    price: int = Field(..., examples=[7800])
    
    deliveryCompanyId: uuid.UUID = Field(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"])
    deliveryId: uuid.UUID = Field(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"])
    prefix: Optional[CompanyPrefix] = Field(None, examples=[CompanyPrefix.nova])
    
    
class OrderItem(Schema):
    title: str = Field(..., examples=["title"], max_length=99)
    itemPrice: int = Field(..., examples=[400])
    quantity: int = Field(..., examples=[3])
    weight: float = Field(..., examples=[1.4])
    
    @field_validator("weight")
    def check_weight(value):
        return check_decimal_number(value)
    
    
class OrderItemBody(OrderItem):
    pass
    
    
class OrderItemPublic(OrderItem):
    orderId: uuid.UUID = Field(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"])
    totalPrice: int = Field(..., examples=[1200])
    totalWeight: float = Field(..., examples=[4.2])
    
    
class OrderItemsPublic(Schema):
    data: list[OrderItemPublic]
    page: Optional[int] = Field(None, examples=[1])
    count: int = Field(..., examples=[1])
    hasNext: bool = Field(..., examples=[False])
    total: int = Field(..., examples=[1])


class UpdatedOrdersPublic(Schema):
    data: list[OrderPublic]
