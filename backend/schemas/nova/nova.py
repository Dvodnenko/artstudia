import uuid

from pydantic import Field, field_validator

from backend.utils.schema import Schema
from backend.schemas.enums.nova import Source


class CacheStatusPublic(Schema):
    isCached: bool = Field(examples=[False])
    timeToExpire: int = Field(examples=[0])


# LOCALITIES

class Locality(Schema):
    fullTitle: str = Field(examples=['м. Київ (Київська обл.)'])
    title: str = Field(examples=["Київ"])
    cityRef: uuid.UUID = Field(examples=["0d096b5c-b7b5-11e9-8c22-005056b24375"])
    localityType: str = Field(examples=["місто"])
    localityTypeShorthand: str = Field(examples=["м"])
    region: str = Field(examples=["Київська"])
    
    
class LocalitiesPublic(Schema):
    data: list[Locality]
    source: Source


# POINTS
    
class Point(Schema):
    title: str = Field(examples=["Відділення №79 (до 30 кг на одне місце ): Ж/М Тополя-3, 3, прим. 137"])
    ref: uuid.UUID = Field(examples=["fe5ca17e-b359-11e4-a77a-005056887b8d"])
    cityRef: uuid.UUID = Field(examples=["db5c88f0-391c-11dd-90d9-001a92567626"])
    warehouseTypeRef: uuid.UUID = Field(examples=["841339c7-591a-42e2-8233-7a0a00f0ed6f"])

    
class PointsPublic(Schema):
    data: list[Point]
    source: Source


# ORDERS
    
class Order(Schema):
    pass


class OrderBody(Order):
    pass


class OrderPublic(Order):
    pass


class OrderPriceBody(Schema):
    citySenderRef: uuid.UUID = Field(examples=["fc5f1e3c-928e-11e9-898c-005056b24375"])
    cityRecipientRef: uuid.UUID = Field(examples=["8e1718f5-1972-11e5-add9-005056887b8d"])
    weight: float = Field(examples=[1.4])
    cost: int = Field(examples=[400])

    @field_validator("weight")
    def check_decimals(value):
        str_decimal = str(value)
        if '.' in str_decimal:
            decimal_part = str_decimal.split('.')[1]
            if len(decimal_part) != 1:
                raise ValueError("Number must contain only one digit after point")
        else:
            raise ValueError("Not decimal number")
        return value


class OrderPricePublic(Schema):
    cost: int = Field(examples=[105])
    costRedelivery: int = Field(examples=[30])


class OrderTrackPublic(Schema):
    pass
