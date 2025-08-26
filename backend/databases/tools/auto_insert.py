import asyncio
from pathlib import Path

from backend.config import PG_CONFIG
from backend.databases.pg_manager import pg_manager, check_pg_connection
from backend.databases.tools.perfume_data import data_photos
from backend.models.perfume import Perfume


BASE_DIR = Path(__file__).resolve().parent          # .../backend/databases/tools
dir_photo = BASE_DIR / "photos"


async def add_perfumes():
    pg_manager.init(PG_CONFIG)  # Ініціалізуємо базу даних PostgreSQL
    await check_pg_connection()  # Перевіряємо підключення до БД


    async with pg_manager.session() as session:
        for p in dir_photo.iterdir():
            if not p.is_file() or p.suffix.lower() != ".png":
                continue

            name = p.name  # например: "Back to Black By Kilian.png"
            data = data_photos.get(name)
            if not data:
                # пропустим, либо создай дефолт: print предупреждение
                print(f"[WARN] Нет данных в data_photos для: {name}")
                continue

            perfume = Perfume(
                title=data["title"],
                price=data["price"],
                currency=data["currency"],  # PriceCurrencyEnum
                available=data["available"],
                weight=data["weight"],

                volume=data["volume"],  # list[float]
                description=data["description"],

                first_notes=data["first_notes"],  # list[str]
                perfume_heart=data["perfume_heart"],
                last_notes=data["last_notes"],

                sex=data["sex"],  # list[str]
                nature_of_the_aroma=data["nature_of_the_aroma"],
            )
            session.add(perfume)
            print(f"Create successfully: {name}")

        await session.commit()


if __name__ == "__main__":
    asyncio.run(add_perfumes())