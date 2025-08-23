from typing import Annotated, Union
from uuid import UUID

from fastapi import Depends, UploadFile, File

from backend.api.dependencies.db import Session_dp
from backend.api.dependencies.scope import admin_scope_dp
from backend.services.product import ProductService
from backend.repositories.ppp import ProductRepository, ProductBaseRepository
from backend.schemas.product import ProductSchema, ProductSchemaFull, parse_product


async def service_dep(session: Session_dp):
    return ProductService(
        session=session,
        product_base_repo=ProductBaseRepository(session=session),
        product_repo=ProductRepository(session=session),
    )

product_service = Annotated[ProductService, Depends(service_dep)]

async def create_product_dep(
    service: product_service,
    image: UploadFile = File(...),
    data: ProductSchema = Depends(parse_product),
    admin_scope = admin_scope_dp,
) -> Union[int, UUID]:
    product_id = await service.create_product(img=image, data=data)
    return product_id

async def get_all_products_dep(
    service: product_service
):
    products = await service.get_all_products()
    return products

async def get_product_image(
    service: product_service,
    title: str
):
    image = await service.get_product_image(title)
    return image

async def delete_product(
    service: product_service,
    id: UUID
):
    product = await service.delete_product(id)
    return product

async def get_one_product(
    service: product_service,
    id: UUID
):
    p = await service.get_one_product(id)
    return p


CreateProduct = Annotated[Union[int, UUID], Depends(create_product_dep)]
ProductImage = Depends(get_product_image)
AllProducts = Annotated[list[ProductSchema], Depends(get_all_products_dep)]
OneProduct = Annotated[ProductSchemaFull, Depends(get_one_product)]
DeleteProduct = Annotated[ProductSchema, Depends(delete_product)]
