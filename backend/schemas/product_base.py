from typing import Optional

from pydantic import BaseModel, ConfigDict, Field
from fastapi import Form

from .enums.currency import PriceCurrencyEnum


class ProductBaseSchema(BaseModel):
    title: str
    description: Optional[str] = Form(None)
    price: int
    currency: PriceCurrencyEnum
    available: int = Field(gt=0)
    weight: float = Field(gt=0, description='Product weight (in kilograms)')
    type: str

    model_config = ConfigDict(from_attributes=True)
