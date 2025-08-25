from pydantic import BaseModel, Field


class EntityNotFoundError404(BaseModel):
    detail: str = Field(examples=['Product not found', 'Perfume not found', 'Cart not found'])
