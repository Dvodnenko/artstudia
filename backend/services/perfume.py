from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import UploadFile, HTTPException, status

from backend.utils.service import Service
from backend.utils.repository import Repository
from backend.schemas import PerfumeSchema, PerfumeSchemaOut
from backend.models import Perfume
from backend.databases.redis_manager import redis_manager
from backend.services.photo import hex_to_image


class PerfumeService(Service):
    def __init__(
            self, 
            session: AsyncSession,
            perfume_base_repo: Repository,
            perfume_repo: Repository,
    ): 
        self.session = session
        self.perfume_base_repo = perfume_base_repo
        self.perfume_repo = perfume_repo

    async def create_perfume(
            self,
            img: UploadFile, 
            data: PerfumeSchema,
    ):
        img_in_hex = await img.read()
        img_in_hex = img_in_hex.hex()
        perfume = await Perfume.create(session=self.session, photo_in_hex=img_in_hex, **data.model_dump())
        await redis_manager.add_photo(type=data.type, id=perfume.id, photo=img_in_hex)
        return PerfumeSchemaOut.model_validate(perfume)
    
    async def get_all_perfumes(self):
        orm_perfumes, _, _ = await self.perfume_repo.select_all()
        return [PerfumeSchemaOut.model_validate(p) for p in orm_perfumes]
    
    async def get_perfume_image(self, id: UUID):
        image = await redis_manager.get_photo(type='perfume', id=id)
        return hex_to_image(image)

    async def delete_perfume(self, id: UUID):
        p = await Perfume.get(session=self.session, field=Perfume.id, value=id)
        if not p:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail='Product not found'
            )
        await Perfume.delete(session=self.session, id=id)
        await redis_manager.delete_photo(type='perfume', id=id)
        return PerfumeSchemaOut.model_validate(p)

    async def get_one_perfume(self, id: UUID):
        p = await Perfume.get(session=self.session, field=Perfume.id, value=id)
        if not p:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail='Product not found'
            )
        return PerfumeSchemaOut.model_validate(p)
