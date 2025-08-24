from fastapi import APIRouter

from backend.api.dependencies.cart import CreateCart, AddItem, GetCartInfo, RemoveItem, ChangeItemQuantity


carts_r = APIRouter(tags=['carts'], prefix='/carts')


@carts_r.post('/create')
async def create_cart(data: CreateCart):
    return data

@carts_r.post('/add_product')
async def add_product(data: AddItem):
    return data

@carts_r.get('/cart_info')
async def get_cart_info(data: GetCartInfo):
    return data

@carts_r.delete('/remove_product')
async def remove_product(data: RemoveItem):
    return data

@carts_r.put('/change_quantity')
async def change_quantity(data: ChangeItemQuantity):
    return data
