from uuid import UUID

from pydantic import BaseModel


class AddToCartSchema(BaseModel):
    product_id: UUID
    cart_id: UUID
