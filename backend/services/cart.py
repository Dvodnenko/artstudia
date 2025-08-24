from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload, with_polymorphic

from backend.utils.service import Service
from backend.utils.repository import Repository
from backend.schemas import CartSchemaOut, PaintingSchemaOut, PerfumeSchemaOut, ProductSchemaOut, CartItemSchemaOut
from backend.models import Cart, ProductBase, CartItem, Painting, Perfume, Product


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

        OUT_SCHEMAS = {
            'painting': PaintingSchemaOut,
            'perfume': PerfumeSchemaOut,
            'product': ProductSchemaOut
        }

        schema = OUT_SCHEMAS.get(product.type)

        cart_item = CartItem(quantity=1, product_id=product_id, cart_id=cart_id)
        self.session.add(cart_item)
        await self.session.commit()

        return schema.model_validate(product)
    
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

        OUT_SCHEMAS = {
            'painting': PaintingSchemaOut,
            'perfume': PerfumeSchemaOut,
            'product': ProductSchemaOut
        }

        schema = OUT_SCHEMAS.get(cart_item.product.type)

        await self.session.delete(cart_item)
        await self.session.commit()

        return schema.model_validate(cart_item.product)

    async def change_item_quantity(
        self,
        cart_id: UUID,
        product_id: UUID,
        new_quantity: int
    ):
        query = select(CartItem).where(CartItem.cart_id == cart_id).where(CartItem.product_id == product_id)
        result = await self.session.execute(query)
        cart_item = result.scalars().first()
        cart_item.quantity = new_quantity

        await self.session.commit()

        return CartItemSchemaOut.model_validate(cart_item)

    async def get_cart_info(self, cart_id: UUID):
        stmt = (
            select(Cart)
            .where(Cart.id == cart_id)
            .options(selectinload(Cart.cart_items))
        )
        result = await self.session.execute(stmt)
        cart = result.scalars().first()

        info = {
            'status': cart.status,
            'created_at': cart.created_at,
            'cart_items': [CartItemSchemaOut.model_validate(item) for item in cart.cart_items],
        }

        return info
