from pydantic import Field

from backend.utils.exception_schema import ExceptionSchema


class CacheError400(ExceptionSchema):
    detail: str = Field(examples=['Data is already cached'])


# LOCALITIES

class LocalitiesCacheError400(ExceptionSchema):
    detail: str = Field(examples=["Cached data is not found. Use POST /nova/localities/cache"])


# POINTS

class PointsCacheError400(ExceptionSchema):
    detail: str = Field(examples=['Cached data is not found. Use POST /nova/points/cache'])


# ORDERS

class GetOrderError422(ExceptionSchema):
    detail: str = Field(examples=['Id was not found'])
    
    
class CreateOrderError422(ExceptionSchema):
    detail: str = Field(examples=['Invalid data sent'])
    
    
class OrderPriceError422(ExceptionSchema):
    detail: str = Field(examples=['Invalid data sent'])
    
    
class OrderTrackError422(ExceptionSchema):
    detail: str = Field(examples=['TTN was not found'])


class CreateOrderError400(ExceptionSchema):
    detail: str = Field(examples=['ReCAPTCHA failed'])
