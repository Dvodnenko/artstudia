from pydantic import Field

from backend.utils.schema import Schema
from backend.schemas.enums.nova import Source


class CacheStatusPublic(Schema):
    isCached: bool = Field(examples=[False])
    timeToExpire: int = Field(examples=[0])


class Locality(Schema):
    fullTitle: str = Field(examples=['м. Київ (Київська обл.)'])
    title: str = Field(examples=["Київ"])
    cityRef: str = Field(examples=["0d096b5c-b7b5-11e9-8c22-005056b24375"])
    localityType: str = Field(examples=["місто"])
    localityTypeShorthand: str = Field(examples=["м"])
    region: str = Field(examples=["Київська"])
    
    
class LocalitiesPublic(Schema):
    data: list[Locality]
    source: Source
    
    
class Point(Schema):
    title: str = Field(examples=["Відділення №79 (до 30 кг на одне місце ): Ж/М Тополя-3, 3, прим. 137"])
    ref: str = Field(examples=["fe5ca17e-b359-11e4-a77a-005056887b8d"])
    cityRef: str = Field(examples=["db5c88f0-391c-11dd-90d9-001a92567626"])
    warehouseTypeRef: str = Field(examples=["841339c7-591a-42e2-8233-7a0a00f0ed6f"])

    
class PointsPublic(Schema):
    data: list[Point]
    source: Source


# class LocalityDepartment(Locality):
#     pass


# class LocalityParcelLocker(Locality):
#     pass

# class PointDepartment(Point):
#     pass


# class PointParcelLocker(Point):
#     pass
