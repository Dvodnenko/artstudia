from fastapi import APIRouter, status

from backend.schemas import CartItemSchemaOut, CartSchemaOut
from backend.schemas.exceptions import EntityNotFoundError404
from backend.schemas.action import ActionResponse
from backend.api.dependencies.cart import CreateCart, AddItem, GetCartInfo, RemoveItem, ChangeItemQuantity


carts_r = APIRouter(tags=['carts'], prefix='/carts')


@carts_r.post(
    '/create', 
    response_model=CartSchemaOut, 
    description='creates new cart and return it',
    status_code=status.HTTP_201_CREATED,
)
async def create_cart(data: CreateCart):
    return data

@carts_r.post(
        '/add_product',
        response_model=CartItemSchemaOut,
        status_code=status.HTTP_201_CREATED,
        description='adds a product to cart and return this cart item object',
        responses={
            404: {'model': EntityNotFoundError404}
        }
)
async def add_product(data: AddItem):
    return data

@carts_r.get(
        '/cart_info',
        description='returns all the info about cart',
        response_model=CartSchemaOut,
        status_code=status.HTTP_200_OK,
        responses={
            404: {'model': EntityNotFoundError404}
        }
)
async def get_cart_info(data: GetCartInfo):
    return data

@carts_r.delete(
        '/remove_product',
        description='remove item from cart',
        response_model=ActionResponse,
        status_code=status.HTTP_200_OK,
        responses={
            400: {'model': EntityNotFoundError404}
        }
)
async def remove_product(data: RemoveItem):
    return data

@carts_r.put(
        '/change_quantity',
        response_model=CartItemSchemaOut,
        status_code=status.HTTP_200_OK,
        responses={
            404: {'model': EntityNotFoundError404}
        }
)
async def change_quantity(data: ChangeItemQuantity):
    return data
