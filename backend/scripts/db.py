import asyncio

from sqlalchemy import insert

from backend.databases.pg_manager import script_session
from backend.models.delivery_company import DeliveryCompany
from backend.schemas.enums.shipping import CompanyPrefix


# poetry run python -m backend.scripts.db


async def fill_delivery_company():
    async with script_session() as session:
        companies = [
            DeliveryCompany(title="nova", prefix=CompanyPrefix.nova)
        ]
        session.add_all(companies)
        await session.commit()


async def main():
    await fill_delivery_company()
    
    
asyncio.run(main())
