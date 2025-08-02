from pydantic import Field

from backend.utils.schema import Schema
from backend.schemas.enums.meest import Source


class CacheStatusPublic(Schema):
    isCached: bool = Field(examples=[False])
    timeToExpire: int = Field(examples=[0])


class Locality(Schema):
    pass
    
    
class LocalitiesPublic(Schema):
    data: list[Locality]
    source: Source
    
    
class Point(Schema):
    pass
    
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
    pass


class OrderPricePublic(Schema):
    pass


class OrderTrackPublic(Schema):
    pass
