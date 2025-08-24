from backend.utils.repository import SQLAlchemyRepository
from backend.models import Cart, CartItem


class CartRepository(SQLAlchemyRepository):
    model = Cart

class CartItemRepository(SQLAlchemyRepository):
    model = CartItem
