import uuid

from fastapi import HTTPException, status
from sqlalchemy import select

from backend.api.dependencies.db import Session_dp
from backend.models import Cart, CartItem, ProductBase


async def add_item(
        session: Session_dp,
        cart_id: uuid.UUID,
        product_id: uuid.UUID,
        quantity: int = 1
):
    cart = await Cart.get(session=session, field=Cart.id, value=cart_id)
    product = await ProductBase.get(session=session, field=ProductBase.id, value=product_id)

    query = select(CartItem).where(CartItem.cart_id == cart.id).where(CartItem.product_id == product.id)
    result = await session.execute(query)
    cart_item = result.scalars().first()

    if not cart_item: # user did not add the product to their cart AT ALL yet
        if quantity > product.available:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail={'error': 'Quantity is Too Big'})
        cart_item = CartItem(quantity=quantity, product_id=product_id, 
                             cart_id=cart_id, product=product, cart=cart)
        session.add(cart_item)
    else: # user already has some of this product in their cart
        if cart_item.quantity + quantity > product.available:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail={'error': 'Quantity is Too Big'})
        cart_item.quantity += quantity

    await session.commit()

    return 201


async def remove_item(
        session: Session_dp,
        cart_id: uuid.UUID,
        product_id: uuid.UUID
):
    cart = await Cart.get(session=session, field=Cart.id, value=cart_id)
    cart_item = await CartItem.get(session=session, field=CartItem.product_id, value=product_id)
 
    for item in cart.cart_items:
        if str(item.product_id) == product_id:
            cart.update_total_price()

            if cart_item.quantity > 1:
                cart_item.quantity -= 1
            elif cart_item.quantity == 1:
                await session.delete(cart_item)

            await session.commit()

    cart.update_total_price()
    await session.commit()

    return 203
