from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from backend.api.dependencies.painting import CreatePainting, AllPaintings, PaintingImage, DeletePainting, OnePainting


painting_r = APIRouter(tags=['paintings'], prefix='/paintings')


@painting_r.post('/create')
async def create_painting(data: CreatePainting):
    return data

@painting_r.get('/get_one')
async def get_product_photo(data = PaintingImage):
    return StreamingResponse(data, media_type='image/png')

@painting_r.get('/get_all')
async def get_all(data: AllPaintings):
    return data

@painting_r.delete('/delete')
async def delete(data: DeletePainting):
    return data

@painting_r.get('/info')
async def get_info(data: OnePainting):
    return data
