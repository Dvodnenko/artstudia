from typing import Optional

from pydantic import Field

from backend.utils.schema import Schema


class Pagination(Schema):
    page: Optional[int] = Field(None, examples=[1])
    count: int = Field(..., examples=[1])
    hasNext: bool = Field(..., examples=[False])
    total: int = Field(..., examples=[1])
