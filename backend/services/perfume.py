from uuid import UUID
from typing import Iterable

from sqlalchemy import select, and_, cast, func
from sqlalchemy.orm import with_polymorphic
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.dialects.postgresql import VARCHAR, ARRAY, INTEGER
from fastapi import UploadFile
from fastapi import UploadFile, HTTPException, status

from backend.schemas.perfume import PerfumeFilteringModel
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

    async def get_filtered_perfumes(self, f: PerfumeFilteringModel):
        P = with_polymorphic(Perfume, [], aliased=True)
        stmt = select(P).select_from(P)
        clauses = []

        def unaccent_lower(expr):
            return func.lower(expr)

        if f.title:
            clauses.append(unaccent_lower(P.title).ilike(f"%{f.title.lower()}%"))

        if f.price_start is not None:
            clauses.append(P.price >= f.price_start)
        if f.price_end is not None:
            clauses.append(P.price <= f.price_end)
        if f.currency is not None:
            clauses.append(P.currency == f.currency)

        def overlap_str(col, values: Iterable[str]):
            values = [v for v in values if v is not None]
            if not values:
                return None
            return col.op("&&")(cast(values, ARRAY(VARCHAR())))

        def overlap_int(col, values: Iterable[int]):
            values = [v for v in values if v is not None]
            if not values:
                return None
            return col.op("&&")(cast(values, ARRAY(INTEGER())))

        if f.volume:
            # Конвертируем IntEnum значения в имена констант (в БД хранятся как ML_50, ML_75...)
            volume_values = [v.name for v in f.volume]
            c = overlap_str(P.volume, volume_values)
            if c is not None:
                clauses.append(c)

        for field_name, values in [
            ("first_notes", f.first_notes),
            ("perfume_heart", f.perfume_heart),
            ("last_notes", f.last_notes),
            ("sex", f.sex),
            ("nature_of_the_aroma", f.nature_of_the_aroma),
        ]:
            if values:
                col = getattr(P, field_name)
                # Конвертируем enum значения в имена констант (в БД хранятся по именам)
                enum_names = [v.name for v in values]
                c = overlap_str(col, enum_names)
                if c is not None:
                    clauses.append(c)

        if clauses:
            stmt = stmt.where(and_(*clauses))

        orm_perfumes = (await self.session.execute(stmt)).scalars().all()
        return orm_perfumes

