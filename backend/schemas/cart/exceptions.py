from pydantic import BaseModel, Field


class CartNotFoundError404(BaseModel):
    detail: str = Field(examples=['Cart not found'])
