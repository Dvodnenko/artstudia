from fastapi import APIRouter, status
from fastapi.responses import StreamingResponse

from backend.api.dependencies.painting import CreatePainting, AllPaintings, PaintingImage, DeletePainting, OnePainting
from backend.schemas import PaintingSchemaOut
from backend.schemas.exceptions import EntityNotFoundError404


painting_r = APIRouter(tags=['paintings'], prefix='/paintings')


@painting_r.post(
        '/create',
        description='creates new painting',
        status_code=status.HTTP_201_CREATED,
        response_model=PaintingSchemaOut,
)
async def create_painting(data: CreatePainting):
    return data

@painting_r.get(
        '/get_one',
        description='streams the image of provided product'
)
async def get_product_photo(data = PaintingImage):
    return StreamingResponse(data, media_type='image/png')

@painting_r.get(
        '/get_all',
        description='returns all paintings',
        status_code=status.HTTP_200_OK,
        response_model=list[PaintingSchemaOut],
)
async def get_all(data: AllPaintings):
    return data

@painting_r.delete(
        '/delete',
        description='deletes painting',
        status_code=status.HTTP_204_NO_CONTENT,
        responses={
            404: {'model': EntityNotFoundError404}
        },
)
async def delete(data: DeletePainting):
    return data

@painting_r.get(
        '/info',
        description='returns one painting',
        status_code=status.HTTP_200_OK,
        response_model=PaintingSchemaOut,
        responses={
            404: {'model': EntityNotFoundError404}
        },
)
async def get_info(data: OnePainting):
    return data
