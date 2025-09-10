from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload

from backend.utils.service import Service
from backend.utils.repository import Repository
from backend.schemas import (CartSchemaOut, PaintingSchemaOut, PerfumeSchemaOut, ProductSchemaOut, 
                             CartItemSchemaOut)
from backend.schemas.action import ActionResponse
from backend.models import Cart, ProductBase, CartItem


class CartService(Service):
    def __init__(
            self, 
            session: AsyncSession,
            cart_repo: Repository,
    ): 
        self.session = session
        self.cart_repo = cart_repo

    async def create_cart(self):
        cart = await Cart.create(self.session)
        return CartSchemaOut(
            id=cart.id, 
            status=cart.status, 
            created_at=cart.created_at, 
            items=[] # cart was just created, so logically there are no cart items yet
        )
    
    async def add_item(
        self,
        cart_id: UUID,
        product_id: UUID,
    ):
        product = await ProductBase.get(session=self.session, field=ProductBase.id, value=product_id)
        cart = await Cart.get(session=self.session, field=Cart.id, value=cart_id)

        if not cart:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail='Cart not found'
            )

        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail='Product not found'
            )

        OUT_SCHEMAS = {
            'painting': PaintingSchemaOut,
            'perfume': PerfumeSchemaOut,
            'product': ProductSchemaOut
        }

        product_schema_out = OUT_SCHEMAS.get(product.type).model_validate(product)

        cart_item = CartItem(quantity=1, product_id=product_id, cart_id=cart_id)
        self.session.add(cart_item)
        await self.session.commit()

        return CartItemSchemaOut(
            id=cart_item.id,
            quantity=cart_item.quantity,
            product=product_schema_out
        )

    async def remove_item(
        self,
        cart_id: UUID,
        product_id: UUID,
    ):
        query = await self.session.execute(
            select(CartItem)
            .where(CartItem.cart_id == cart_id)
            .where(CartItem.product_id == product_id)
        )
        cart_item = query.scalars().first()

        if not cart_item:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail='This cart does not contain this product'
            )

        await self.session.delete(cart_item)
        await self.session.commit()

        return ActionResponse(
            status_code=status.HTTP_200_OK,
            detail='Item removed'
        )

    async def change_item_quantity(
        self,
        cart_id: UUID,
        product_id: UUID,
        new_quantity: int
    ):
        query = select(CartItem).where(CartItem.cart_id == cart_id).where(CartItem.product_id == product_id)
        result = await self.session.execute(query)
        cart_item = result.scalars().first()

        if not cart_item:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail='This cart does not contain this product'
            )

        if new_quantity > cart_item.product.available:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail='New quantity too big'
            )

        cart_item.quantity = new_quantity

        await self.session.commit()

        return CartItemSchemaOut(
            id=cart_item.id,
            quantity=new_quantity,
            product=cart_item.product
        )

    async def get_cart_info(self, cart_id: UUID):
        stmt = (
            select(Cart)
            .where(Cart.id == cart_id)
            .options(selectinload(Cart.cart_items))
        )
        result = await self.session.execute(stmt)
        cart = result.scalars().first()

        if not cart:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail='Cart not found'
            )
        
        return CartSchemaOut(
            id=cart.id,
            status=cart.status,
            created_at=cart.created_at,
            items=[CartItemSchemaOut.model_validate(item) for item in cart.cart_items]
        )
