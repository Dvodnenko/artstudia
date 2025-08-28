import asyncio
from pathlib import Path
from backend.config import PG_CONFIG
from backend.databases.pg_manager import pg_manager, check_pg_connection
from backend.databases.tools.perfume_data import data_photos
from backend.models.perfume import Perfume
from backend.databases.redis_manager import redis_manager

BASE_DIR = Path(__file__).resolve().parent
dir_photo = BASE_DIR / "photos"

async def add_perfumes():
    pg_manager.init(PG_CONFIG)
    redis_manager.init()
    await check_pg_connection()

    async with pg_manager.session() as session:
        try:
            for p in dir_photo.glob("*.png"):
                name = p.name
                data = data_photos.get(name)
                if not data:
                    continue

                perfume = Perfume(
                    title=data["title"],
                    price=data["price"],
                    currency=data["currency"],
                    available=data["available"],
                    weight=data["weight"],
                    volume=data["volume"],
                    description=data["description"],
                    first_notes=data["first_notes"],
                    perfume_heart=data["perfume_heart"],
                    last_notes=data["last_notes"],
                    sex=data["sex"],
                    nature_of_the_aroma=data["nature_of_the_aroma"],
                )
                session.add(perfume)
                # чтобы получить id сразу:
                await session.flush()

                img_bytes = p.read_bytes()          # <- СИНХРОННО, НО ОК ДЛЯ СКРИПТА
                img_hex = img_bytes.hex()

                await redis_manager.add_photo(
                    type="perfume",               # <- dict, не .type
                    id=perfume.id,                   # <- уже есть после flush()
                    photo=img_hex,
                )

                print(f"Create successfully: {name} (id={perfume.id})")

            await session.commit()
        except Exception:
            await session.rollback()
            raise

if __name__ == "__main__":
    asyncio.run(add_perfumes())
