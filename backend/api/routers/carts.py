import uuid

from fastapi import APIRouter, Form
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload, with_polymorphic

from backend.api.dependencies.db import Session_dp
from backend.models import Cart, CartItem, ProductBase, Painting, Perfume, Product
from backend.api.crud.cart_items import add_item, remove_item, change_item_quantity
from backend.schemas.cart import AddToCartSchema


carts_r = APIRouter(tags=['carts'], prefix='/carts')


@carts_r.post('/create')
async def create_cart(session: Session_dp):
    cart = await Cart.create(session=session)

    return cart.id


@carts_r.post('/add_product')
async def add_product(
    session: Session_dp,
    data: AddToCartSchema
):
    res = await add_item(
        session=session, 
        cart_id=data.cart_id, 
        product_id=data.product_id
    )

    return res


@carts_r.get('/cart_info')
async def get_cart_info(session: Session_dp, cart_id: uuid.UUID):

    stmt = (
        select(CartItem)
        .where(CartItem.cart_id == cart_id)
        .options(selectinload(CartItem.product.of_type(with_polymorphic(ProductBase, [Painting, Perfume, Product]))))
    )
    result = await session.execute(stmt)
    cart_items = result.scalars().all()

    info = {
        'cart_items': [item for item in cart_items],
    }

    return info


@carts_r.delete('/remove_product')
async def remove_product(
    session: Session_dp,
    cart_id: uuid.UUID = Form(...),
    product_id: uuid.UUID = Form(...)
):
    res = await remove_item(
        session=session, 
        cart_id=cart_id, 
        product_id=product_id
    )

    return res


@carts_r.put('/change_quantity')
async def change_quantity(
    session: Session_dp,
    new_quantity: int = Form(1),
    cart_id: uuid.UUID = Form(...),
    product_id: uuid.UUID = Form(...),
):
    res = await change_item_quantity(
        session=session,
        cart_id=cart_id,
        product_id=product_id,
        new_quantity=new_quantity
    )

    return res
