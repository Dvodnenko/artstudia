from typing import Optional
import uuid

from pydantic import Field, field_validator

from backend.utils.schema import Schema
from backend.schemas.order.order import OrderItemBody
from backend.schemas.enums.nova import Source, NewAddress, PaymentMethod, CargoType, ServiceType
from backend.schemas.enums.order import Status
from backend.utils.validation import check_decimal_number, check_phone_number


class CacheStatusPublic(Schema):
    isCached: bool = Field(..., examples=[False])
    timeToExpire: int = Field(..., examples=[0])


# LOCALITIES

class Locality(Schema):
    fullTitle: str = Field(..., examples=['м. Київ (Київська обл.)'])
    title: str = Field(..., examples=["Київ"])
    cityRef: uuid.UUID = Field(..., examples=["0d096b5c-b7b5-11e9-8c22-005056b24375"])
    localityType: str = Field(..., examples=["місто"])
    localityTypeShorthand: str = Field(..., examples=["м"])
    region: str = Field(..., examples=["Київська"])
    
    
class LocalitiesPublic(Schema):
    data: list[Locality]
    source: Source


# POINTS
    
class Point(Schema):
    title: str = Field(..., examples=["Відділення №79 (до 30 кг на одне місце ): Ж/М Тополя-3, 3, прим. 137"])
    ref: uuid.UUID = Field(..., examples=["fe5ca17e-b359-11e4-a77a-005056887b8d"])
    cityRef: uuid.UUID = Field(..., examples=["db5c88f0-391c-11dd-90d9-001a92567626"])
    warehouseTypeRef: uuid.UUID = Field(..., examples=["841339c7-591a-42e2-8233-7a0a00f0ed6f"])

    
class PointsPublic(Schema):
    data: list[Point]
    source: Source


# ORDERS
    
class Order(Schema):
    # payerType: PayerType = Field(..., examples=[PayerType.Recipient])
    weight: float = Field(..., examples=[1.5])
    description: str = Field(..., max_length=99, examples=["Beautiful painting"])
    cost: int = Field(..., examples=[420])
    cityRecipient: uuid.UUID = Field(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"])
    recipientAddress: uuid.UUID = Field(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"])
    recipientPhone: str = Field(..., examples=["+380999999999"])
    recipientFirstName: str = Field(..., examples=["Антон"])
    recipientLastName: str = Field(..., examples=['Андрєєв'])
    redeliveryString: int = Field(..., examples=[420])
    
    @field_validator("weight")
    def check_weight(value):
        return check_decimal_number(value)
    
    @field_validator("recipientPhone")
    def check_phone_numbers(value):
        return check_phone_number(value) 
    

class OrderBody(Order):
    # payment: Payment = Field(..., examples=[Payment.COD])
    recaptchaToken: str = Field(..., examples=["abc"])
    items: list[OrderItemBody]


class OrderPublic(Order):
    id: uuid.UUID = Field(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"])
    ttn: int = Field(..., examples=[20400048799000])
    shippingPrice: int = Field(..., examples=[105])
    orderId: uuid.UUID = Field(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"])
    newAddress: NewAddress = Field(..., examples=[NewAddress.one])
    paymentMethod: PaymentMethod = Field(..., examples=[PaymentMethod.Cash])
    cargoType: CargoType = Field(..., examples=[CargoType.Parcel])
    serviceType: ServiceType = Field(..., examples=[ServiceType.WarehouseWarehouse])
    seatsAmount: str = Field(..., examples=["1"])
    cargoTypeBackward: str = Field(..., examples=["Money"])
    citySender: uuid.UUID = Field(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"])
    sender: uuid.UUID = Field(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"])
    senderAddress: uuid.UUID = Field(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"])
    contactSender: uuid.UUID = Field(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"])
    senderPhone: str = Field(..., examples=["+380999999999"])
    recipient: uuid.UUID = Field(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"])
    contactRecipient: uuid.UUID = Field(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"])
    costRedelivery: int = Field(..., examples=[30])
    profit: int = Field(..., examples=[390])
    recipientBankCard: int = Field(..., examples=['1234567899998765'])


class OrderPriceBody(Schema):
    cityRecipient: uuid.UUID = Field(..., examples=["8e1718f5-1972-11e5-add9-005056887b8d"])
    weight: float = Field(..., examples=[1.5])
    cost: int = Field(..., examples=[420])

    @field_validator("weight")
    def check_weight(value):
        return check_decimal_number(value)


class OrderPricePublic(Schema):
    cost: int = Field(..., examples=[105])
    costRedelivery: int = Field(..., examples=[30])


class OrderTrackPublic(Schema):
    ttn: int = Field(..., examples=[20400048799000])
    status: Optional[Status] = Field(None, examples=[Status.AwaitingAcceptance])
    novaStatus: str = Field(..., examples=["Відправник самостійно створив цю накладну, але ще не надав до відправки"])
    novaStatusCode: int = Field(..., examples=[1])
