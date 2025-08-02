from pydantic import Field

from backend.utils.exception_schema import ExceptionSchema


class GetByIdError422(ExceptionSchema):
    detail: str = Field(..., examples=["Id was not found"])


class GetOrderError422(GetByIdError422):
    pass


class GetOrderItemsError422(GetByIdError422):
    pass
