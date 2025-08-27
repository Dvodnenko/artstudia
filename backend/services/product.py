from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import UploadFile, HTTPException, status

from backend.utils.service import Service
from backend.utils.repository import Repository
from backend.schemas import ProductSchema, ProductSchemaOut
from backend.models import Product
from backend.databases.redis_manager import redis_manager
from backend.services.photo import hex_to_image


class ProductService(Service):
    def __init__(
            self, 
            session: AsyncSession,
            product_base_repo: Repository,
            product_repo: Repository,
    ): 
        self.session = session
        self.product_base_repo = product_base_repo
        self.product_repo = product_repo

    async def create_product(
            self,
            img: UploadFile, 
            data: ProductSchema,
    ):
        img_in_hex = await img.read()
        img_in_hex = img_in_hex.hex()
        product = await Product.create(session=self.session, photo_in_hex=img_in_hex, **data.model_dump())
        await redis_manager.add_photo(type=data.type, id=Product.id, photo=img_in_hex)
        return ProductSchemaOut.model_validate(product)
    
    async def get_all_products(self):
        orm_products, _, _ = await self.product_repo.select_all()
        return [ProductSchemaOut.model_validate(p) for p in orm_products]
    
    async def get_product_image(self, id: UUID):
        image = await redis_manager.get_photo(type='product', id=id)
        return hex_to_image(image)

    async def delete_product(self, id: UUID):
        p = await Product.get(session=self.session, field=Product.id, value=id)
        if not p:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail='Product not found'
            )
        await Product.delete(session=self.session, id=id)
        await redis_manager.delete_photo(type='product', id=id)
        return ProductSchemaOut.model_validate(p)

    async def get_one_product(self, id: UUID):
        p = await Product.get(session=self.session, field=Product.id, value=id)
        if not p:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail='Product not found'
            )
        return ProductSchemaOut.model_validate(p)
