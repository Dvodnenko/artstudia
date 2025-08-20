import uuid

from sqlalchemy import select

from backend.api.dependencies.db import Session_dp
from backend.models import Cart, CartItem, ProductBase


async def add_item(
    session: Session_dp,
    cart_id: uuid.UUID,
    product_id: uuid.UUID,
):
    cart = await Cart.get(session=session, field=Cart.id, value=cart_id)
    product = await ProductBase.get(session=session, field=ProductBase.id, value=product_id)

    cart_item = CartItem(quantity=1, product_id=product_id, cart_id=cart_id, product=product, cart=cart)
    session.add(cart_item)
    await session.commit()

    return 201


async def remove_item(
    session: Session_dp,
    cart_id: uuid.UUID,
    product_id: uuid.UUID
):
    query = select(CartItem).where(CartItem.cart_id == cart_id).where(CartItem.product_id == product_id)
    result = await session.execute(query)
    cart_item = result.scalars().first()

    session.delete(cart_item)

    await session.commit()

    return 203


async def change_item_quantity(
    session: Session_dp,
    cart_id: uuid.UUID,
    product_id: uuid.UUID,
    new_quantity: int
):
    query = select(CartItem).where(CartItem.cart_id == cart_id).where(CartItem.product_id == product_id)
    result = await session.execute(query)
    cart_item = result.scalars().first()
    cart_item.quantity = new_quantity

    await session.commit()

    return 201
