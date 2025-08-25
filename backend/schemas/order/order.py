from typing import Optional
import uuid
import datetime

from pydantic import Field, field_validator

from backend.utils.schema import Schema
from backend.schemas.pagination import Pagination
from backend.schemas.enums.order import Status, Payment
from backend.schemas.enums.shipping import CompanyPrefix
from backend.utils.validation import check_decimal_number


class OrderPublic(Schema):
    id: uuid.UUID = Field(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"])
    status: Status = Field(..., examples=[Status.AwaitingAcceptance])
    payment: Payment = Field(..., examples=[Payment.COD])
    price: int = Field(..., examples=[7800])
    
    deliveryCompanyId: uuid.UUID = Field(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"])
    deliveryId: uuid.UUID = Field(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"])
    prefix: Optional[CompanyPrefix] = Field(None, examples=[CompanyPrefix.nova])
    
    createdAt: datetime.datetime = Field(..., examples=["2025-07-02T00:28:57.553668"])
    updatedAt: datetime.datetime = Field(..., examples=["2025-07-02T00:28:57.553668"])
    
    
class OrderItem(Schema):
    title: str = Field(..., examples=["title"], max_length=99)
    itemPrice: int = Field(..., examples=[140])
    quantity: int = Field(..., examples=[3])
    weight: float = Field(..., examples=[0.5])
    
    @field_validator("weight")
    def check_weight(value):
        return check_decimal_number(value)
    
    
class OrderItemBody(OrderItem):
    productId: uuid.UUID = Field(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"])
    
    
class OrderItemPublic(OrderItem):
    id: uuid.UUID = Field(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"])
    orderId: uuid.UUID = Field(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"])
    totalPrice: int = Field(..., examples=[420])
    totalWeight: float = Field(..., examples=[1.5])
    
    
class OrderItemsPublic(Pagination):
    data: list[OrderItemPublic]
    
    
class OrdersPublic(Pagination):
    data: list[OrderPublic]


class UpdatedOrdersPublic(Schema):
    novaOrderUpdatesCount: int = Field(..., examples=[1])
    orderUpdatesCount: int = Field(..., examples=[1])
    # data: list[OrderPublic]
