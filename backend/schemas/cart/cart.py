from uuid import UUID
from datetime import date
from typing import Union

from pydantic import BaseModel, Field

from backend.schemas.enums.cart import CartStatusEnum
from backend.schemas import PaintingSchemaOut, PerfumeSchemaOut, ProductSchemaOut


class AddToCartSchema(BaseModel):
    product_id: UUID
    cart_id: UUID

class ChangeItemQuantitySchema(AddToCartSchema):
    new_quantity: int = Field(gt=0)

class CartItemSchemaOut(BaseModel):
    model_config = {'from_attributes': True}
    # notice that i did not put some fields from DB model
    # 
    # 1. since on frontend we make a request for the whole cart, we do not need cart_id here 
    # (we can get it from cart.id)
    # 2. we do not need product_id, because we can access it from the product object (product.id)
    id: UUID
    quantity: int
    product: Union[PaintingSchemaOut, PerfumeSchemaOut, ProductSchemaOut]


class CartSchemaOut(BaseModel):
    model_config = {'from_attributes': True}

    id: UUID
    status: CartStatusEnum
    created_at: date
    items: list[CartItemSchemaOut]
