from fastapi import APIRouter, status
from fastapi.responses import StreamingResponse
from backend.api.dependencies.perfume import CreatePerfume, AllPerfumes, PerfumeImage, DeletePerfume, OnePerfume, \
    FilteredPerfumes, FirstNotes, HeartNotes, LastNotes, NatureOfTheAroma
from backend.schemas import PerfumeSchemaOut
from backend.schemas.exceptions import EntityNotFoundError404


perfumes_r = APIRouter(tags=['perfumes'], prefix='/perfumes')


@perfumes_r.post(
        '/create',
        description='creates new paiperfumenting',
        status_code=status.HTTP_201_CREATED,
        response_model=PerfumeSchemaOut,
)
async def create_perfume(data: CreatePerfume):
    return data

  
@perfumes_r.post('/get_filtered_all')
async def get_filtered_all(data: FilteredPerfumes):
    return data

  
@perfumes_r.get(
        '/get_all',
        description='returns all perfumes',
        status_code=status.HTTP_200_OK,
        response_model=list[PerfumeSchemaOut],
)
async def get_all(data: AllPerfumes):
    return data


@perfumes_r.get('/get_one')
async def get_product_photo(data = PerfumeImage):
    return StreamingResponse(data, media_type='image/png')

  
@perfumes_r.delete('/delete')
async def delete(data: DeletePerfume):
    return data


@perfumes_r.get(
        '/info',
        description='returns one perfume',
        status_code=status.HTTP_200_OK,
        response_model=PerfumeSchemaOut,
        responses={
            404: {'model': EntityNotFoundError404}
        },
)
async def get_info(data: OnePerfume):
    return data


@perfumes_r.get('/first_notes')
async def get_first_notes(data: FirstNotes):
    return data


@perfumes_r.get('/heart_notes')
async def get_first_notes(data: HeartNotes):
    return data


@perfumes_r.get('/last_notes')
async def get_first_notes(data: LastNotes):
    return data


@perfumes_r.get('/nature_of_the_aroma')
async def get_nature_of_the_aroma(data: NatureOfTheAroma):
    return data
