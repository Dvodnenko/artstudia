from typing import Annotated, Union
from uuid import UUID

from fastapi import Depends, UploadFile, File

from backend.api.dependencies.db import Session_dp
from backend.api.dependencies.scope import admin_scope_dp
from backend.services.perfume import PerfumeService
from backend.repositories.ppp import PerfumeRepository, ProductBaseRepository
from backend.schemas.perfume import PerfumeSchema, PerfumeSchemaFull, parse_perfume, PerfumeFilteringModel
from backend.schemas.enums.perfume import FirstNote, HeartNote, LastNote, NatureOfTheAroma as NatureOfTheAromaEnum


async def service_dep(session: Session_dp):
    return PerfumeService(
        session=session,
        perfume_base_repo=ProductBaseRepository(session=session),
        perfume_repo=PerfumeRepository(session=session),
    )

perfume_service = Annotated[PerfumeService, Depends(service_dep)]

async def create_perfume_dep(
    service: perfume_service,
    image: UploadFile = File(...),
    data: PerfumeSchema = Depends(parse_perfume),
    admin_scope = admin_scope_dp,
) -> Union[int, UUID]:
    perfume_id = await service.create_perfume(img=image, data=data)
    return perfume_id

async def get_all_perfumes_dep(
    service: perfume_service
):
    perfumes = await service.get_all_perfumes()
    return perfumes

async def get_perfume_image(
    service: perfume_service,
    id: UUID
):
    image = await service.get_perfume_image(id)
    return image

async def delete_perfume(
    service: perfume_service,
    id: UUID
):
    perfume = await service.delete_perfume(id)
    return perfume

async def get_one_perfume(
    service: perfume_service,
    id: UUID
):
    p = await service.get_one_perfume(id)
    return p


async def get_filtered_perfumes(
    service: perfume_service,
    f: PerfumeFilteringModel
):
    p = await service.get_filtered_perfumes(f)
    return p

def get_first_notes():
    first_notes = []
    for index, enum in enumerate(FirstNote):
        first_notes.append({'id': index, 'name': enum.value})
    return first_notes

def get_heart_notes():
    heart_notes = []
    for index, enum in enumerate(HeartNote):
        heart_notes.append({'id': index, 'name': enum.value})
    return heart_notes

def get_last_notes():
    last_notes = []
    for index, enum in enumerate(LastNote):
        last_notes.append({'id': index, 'name': enum.value})
    return last_notes

def get_nature_of_the_aroma():
    all = []
    for index, enum in enumerate(NatureOfTheAromaEnum):
        all.append({'id': index, 'name': enum.value})
    return all


CreatePerfume = Annotated[Union[int, UUID], Depends(create_perfume_dep)]
PerfumeImage = Depends(get_perfume_image)
AllPerfumes = Annotated[list[PerfumeSchema], Depends(get_all_perfumes_dep)]
FilteredPerfumes = Annotated[list[PerfumeSchema], Depends(get_filtered_perfumes)]
OnePerfume = Annotated[PerfumeSchemaFull, Depends(get_one_perfume)]
DeletePerfume = Annotated[PerfumeSchema, Depends(delete_perfume)]
FirstNotes = Annotated[list[dict], Depends(get_first_notes)]
HeartNotes = Annotated[list[dict], Depends(get_heart_notes)]
LastNotes = Annotated[list[dict], Depends(get_last_notes)]
NatureOfTheAroma = Annotated[list[dict], Depends(get_nature_of_the_aroma)]
