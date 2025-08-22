import uuid

from sqlalchemy import ForeignKey, select
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.models.base import PGBase
from backend.api.dependencies.db import Session_dp
from backend.models.product_base import ProductBase


class CartItem(PGBase):
    __tablename__ = 'cart_items'
    
    quantity: Mapped[int] = mapped_column()
    product_id: Mapped[uuid.UUID] = mapped_column(ForeignKey('productbases.id'))
    cart_id: Mapped[uuid.UUID] = mapped_column(ForeignKey('carts.id'))

    product = relationship('ProductBase', lazy='selectin')
    cart: Mapped['Cart'] = relationship('Cart', back_populates='cart_items')


    @classmethod
    async def create(cls, session: Session_dp, product_id, quantity, cart):
        product = await session.execute(select(ProductBase).where(ProductBase.id == product_id))
        product = product.scalars().one()
 
        new = CartItem(
            quantity=quantity,
            product_id=product_id,
            cart_id=cart.id,
            product=product,
            cart=cart,
        )

        session.add(new)
        await session.commit()

        return product.title

