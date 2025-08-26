from sa_filters import apply_filters
from sqlalchemy import select

from backend.config import PG_CONFIG
from backend.databases.pg_manager import pg_manager, check_pg_connection
from backend.models.perfume import Perfume


async def perfume_test():
    pg_manager.init(PG_CONFIG)  # Ініціалізуємо базу даних PostgreSQL
    await check_pg_connection()  # Перевіряємо підключення до БД

    async with pg_manager.session() as session:
        smtp = select(Perfume)
        filter_spec = [{"field": "title", "op": "==", "value": "Back to Black By Kilian"}]
        filtered_perfume = apply_filters(smtp, filter_spec)
        result = session.execute(filtered_perfume).all()
        return result


import asyncio

if __name__ == "__main__":
    asyncio.run(perfume_test())