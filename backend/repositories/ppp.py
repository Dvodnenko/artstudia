from backend.utils.repository import SQLAlchemyRepository
from backend.models import Painting, Perfume, Product, ProductBase


class ProductBaseRepository(SQLAlchemyRepository):
    model = ProductBase

class PaintingRepository(SQLAlchemyRepository):
    model = Painting

class PerfumeRepository(SQLAlchemyRepository):
    model = Perfume

class ProductRepository(SQLAlchemyRepository):
    model = Product
