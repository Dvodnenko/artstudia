from typing import Annotated
from uuid import UUID

from fastapi import Depends

from backend.api.dependencies.db import Session_dp
from backend.services.cart import CartService
from backend.repositories.cart import CartRepository
from backend.schemas import (
    CartSchemaOut, AddToCartSchema, ChangeItemQuantitySchema, 
    PaintingSchemaOut, CartItemSchemaOut
)
from backend.schemas.action import ActionResponse


async def service_dep(session: Session_dp):
    return CartService(
        session=session,
        cart_repo=CartRepository(session=session),
    )

cart_service = Annotated[CartService, Depends(service_dep)]


async def create_cart_dep(
    service: cart_service,
) -> CartSchemaOut:
    cart = await service.create_cart()
    return cart

async def add_item_dep(
    service: cart_service,
    data: AddToCartSchema
) -> CartItemSchemaOut:
    cart_item = await service.add_item(
        cart_id=data.cart_id, 
        product_id=data.product_id
    )
    return cart_item

async def remove_item_dep(
    service: cart_service,
    cart_id: UUID,
    product_id: UUID
) -> ActionResponse:
    cart_item = await service.remove_item(
        cart_id=cart_id, 
        product_id=product_id
    )
    return cart_item

async def change_item_quantity_dep(
    service: cart_service,
    data: ChangeItemQuantitySchema
) -> CartItemSchemaOut:
    cart_item = await service.change_item_quantity(
        cart_id=data.cart_id, 
        product_id=data.product_id, 
        new_quantity=data.new_quantity
    )
    return cart_item

async def get_cart_info_dep(
    service: cart_service,
    cart_id: UUID,
) -> CartSchemaOut:
    return await service.get_cart_info(cart_id)


CreateCart = Annotated[CartSchemaOut, Depends(create_cart_dep)]
AddItem = Annotated[CartItemSchemaOut, Depends(add_item_dep)]
RemoveItem = Annotated[ActionResponse, Depends(remove_item_dep)]
ChangeItemQuantity = Annotated[CartItemSchemaOut, Depends(change_item_quantity_dep)]
GetCartInfo = Annotated[CartSchemaOut, Depends(get_cart_info_dep)]
