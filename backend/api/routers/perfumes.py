from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from backend.api.dependencies.perfume import CreatePerfume, AllPerfumes, PerfumeImage, DeletePerfume, OnePerfume, \
    FilteredPerfumes

perfumes_r = APIRouter(tags=['perfumes'], prefix='/perfumes')


@perfumes_r.post('/create')
async def create_perfume(data: CreatePerfume):
    return data

@perfumes_r.post('/get_filtered_all')
async def get_filtered_all(data: FilteredPerfumes):
    return data

@perfumes_r.get('/get_all')
async def get_all(data: AllPerfumes):
    return data

@perfumes_r.get('/get_one')
async def get_product_photo(data = PerfumeImage):
    return StreamingResponse(data, media_type='image/png')

@perfumes_r.delete('/delete')
async def delete(data: DeletePerfume):
    return data

@perfumes_r.get('/info')
async def get_info(data: OnePerfume):
    return data
