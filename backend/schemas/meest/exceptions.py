from pydantic import Field

from backend.utils.exception_schema import ExceptionSchema


class CacheError400(ExceptionSchema):
    detail: str = Field(examples=['Data is already cached'])


class LocalitiesCacheError400(ExceptionSchema):
    detail: str = Field(examples=["Cached data is not found. Use POST /meest/localities/cache"])


class PointsCacheError400(ExceptionSchema):
    detail: str = Field(examples=['Cached data is not found. Use POST /meest/points/cache'])
