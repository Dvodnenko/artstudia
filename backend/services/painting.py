from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import UploadFile, HTTPException, status

from backend.utils.service import Service
from backend.utils.repository import Repository
from backend.schemas import PaintingSchema, PaintingSchemaOut
from backend.models.painting import Painting
from backend.databases.redis_manager import redis_manager
from backend.services.photo import hex_to_image


class PaintingService(Service):
    def __init__(
            self, 
            session: AsyncSession,
            painting_base_repo: Repository,
            painting_repo: Repository,
    ): 
        self.session = session
        self.painting_base_repo = painting_base_repo
        self.painting_repo = painting_repo

    async def create_painting(
            self,
            img: UploadFile, 
            data: PaintingSchema,
    ):
        img_in_hex = await img.read()
        img_in_hex = img_in_hex.hex()
        painting = await Painting.create(session=self.session, photo_in_hex=img_in_hex, **data.model_dump())
        await redis_manager.add_photo(type=data.type, id=painting.id, photo=img_in_hex)
        return PaintingSchemaOut.model_validate(painting)
    
    async def get_all_paintings(self):
        orm_paintings, _, _ = await self.painting_repo.select_all()
        return [PaintingSchemaOut.model_validate(p) for p in orm_paintings]
    
    async def get_painting_image(self, id: UUID):
        image = await redis_manager.get_photo(type='painting', id=id)
        return hex_to_image(image)

    async def delete_painting(self, id: UUID):
        p = await Painting.get(session=self.session, field=Painting.id, value=id)
        if not p:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail='Product not found'
            )
        await Painting.delete(session=self.session, id=id)
        await redis_manager.delete_photo(type='painting', id=id)
        return

    async def get_one_painting(self, id: UUID):
        p = await Painting.get(session=self.session, field=Painting.id, value=id)
        if not p:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail='Product not found'
            )
        return PaintingSchemaOut.model_validate(p)
