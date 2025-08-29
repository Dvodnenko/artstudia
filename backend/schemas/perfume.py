from typing import Optional
from uuid import UUID

from pydantic import field_validator, BaseModel, Field
from fastapi import Form

from .product_base import ProductBaseSchema
from .enums.currency import PriceCurrencyEnum
from backend.schemas.enums.perfume import VolumeMl, FirstNote, HeartNote, LastNote, Sex, NatureOfTheAroma

class PerfumeSchema(ProductBaseSchema):
    '''
    In such form admin should provide data to create new perfume
    '''
    volume: list[VolumeMl]
    first_notes: list[FirstNote]
    perfume_heart: list[HeartNote]
    last_notes: list[LastNote]

    model_config = {
        'from_attributes': True
    }

    @field_validator('description')
    def validate_description(v):
        if v == '':
            v = 'Description is empty.'

        return v
    
class PerfumeSchemaOut(PerfumeSchema):
    id: UUID


def parse_perfume(
    title: str = Form(...),
    description: str | None = Form(None),
    price: int = Form(...),
    currency: PriceCurrencyEnum = Form(...),
    volume: float = Form(...),
    available: int = Form(...),
    first_notes: str = Form(...),
    perfume_heart: str = Form(...),
    last_notes: str = Form(...),
    weight: float = Form(...),
) -> PerfumeSchema:
    return PerfumeSchema(
        title=title, description=description, price=price, currency=currency,
        volume=volume, available=available, first_notes=first_notes,
        perfume_heart=perfume_heart, last_notes=last_notes, weight=weight,
        type='perfume',
    )


class PerfumeSchemaFull(PerfumeSchema):
    '''
    In such form database receive new perfume
    '''

    hex_photo: str


class PerfumeFilteringModel(BaseModel):
    title: Optional[str] = Field(None)
    price_start: Optional[float] = Field(default=None)
    price_end: Optional[float] = Field(default=None)
    currency: Optional[PriceCurrencyEnum] = Field(default=None)
    volume: Optional[list[VolumeMl]] = Field(default=None)
    first_notes: Optional[list[FirstNote]] = Field(default=None)
    perfume_heart: Optional[list[HeartNote]] = Field(default=None)
    last_notes: Optional[list[LastNote]] = Field(default=None)
    sex: Optional[list[Sex]] = Field(default=None)
    nature_of_the_aroma: Optional[list[NatureOfTheAroma]] = Field(default=None)
