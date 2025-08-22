from typing import Optional

from pydantic import BaseModel, ConfigDict
from fastapi import Form

from .enums.currency import PriceCurrencyEnum


class ProductBaseSchema(BaseModel):
    title: str
    description: Optional[str] = Form(None)
    price: int
    currency: PriceCurrencyEnum
    available: int
    weight: float
    type: str

    model_config = ConfigDict(from_attributes=True)
