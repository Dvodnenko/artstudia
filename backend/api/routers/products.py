from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from backend.api.dependencies.product import CreateProduct, AllProducts, ProductImage, DeleteProduct, OneProduct


products_r = APIRouter(tags=['products'], prefix='/products')


@products_r.post('/create')
async def create_perfume(data: CreateProduct):
    return data

@products_r.get('/get_one')
async def get_product_photo(data = ProductImage):
    return StreamingResponse(data, media_type='image/png')

@products_r.get('/get_all')
async def get_all(data: AllProducts):
    return data

@products_r.delete('/delete')
async def delete(data: DeleteProduct):
    return data

@products_r.get('/info')
async def get_info(data: OneProduct):
    return data
