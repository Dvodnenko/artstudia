from typing import Annotated, Union
from uuid import UUID

from fastapi import Depends, UploadFile, File

from backend.api.dependencies.db import Session_dp
from backend.api.dependencies.scope import admin_scope_dp
from backend.services.painting import PaintingService
from backend.repositories.ppp import PaintingRepository, ProductBaseRepository
from backend.schemas.painting import PaintingSchema, PaintingSchemaFull, parse_painting


async def service_dep(session: Session_dp):
    return PaintingService(
        session=session,
        painting_base_repo=ProductBaseRepository(session=session),
        painting_repo=PaintingRepository(session=session),
    )

painting_service = Annotated[PaintingService, Depends(service_dep)]

async def create_painting_dep(
    service: painting_service,
    image: UploadFile = File(...),
    data: PaintingSchema = Depends(parse_painting),
    admin_scope = admin_scope_dp,
) -> Union[int, UUID]:
    painting_id = await service.create_painting(img=image, data=data)
    return painting_id

async def get_all_paintings_dep(
    service: painting_service
):
    paintings = await service.get_all_paintings()
    return paintings

async def get_painting_image(
    service: painting_service,
    title: str
):
    image = await service.get_painting_image(title)
    return image

async def delete_painting(
    service: painting_service,
    id: UUID
):
    painting = await service.delete_painting(id)
    return painting

async def get_one_painting(
    service: painting_service,
    id: UUID
):
    p = await service.get_one_painting(id)
    return p


CreatePainting = Annotated[Union[int, UUID], Depends(create_painting_dep)]
PaintingImage = Depends(get_painting_image)
AllPaintings = Annotated[list[PaintingSchema], Depends(get_all_paintings_dep)]
OnePainting = Annotated[PaintingSchemaFull, Depends(get_one_painting)]
DeletePainting = Annotated[PaintingSchema, Depends(delete_painting)]
