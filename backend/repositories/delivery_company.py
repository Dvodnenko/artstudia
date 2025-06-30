from typing import Optional

from sqlalchemy import select, insert

from backend.utils.repository import SQLAlchemyRepository
from backend.models.delivery_company import DeliveryCompany
from backend.schemas.enums.shipping import CompanyPrefix


class DeliveryCompanyRepository(SQLAlchemyRepository):
    model = DeliveryCompany
    
    async def select_one_by_prefix(self, prefix: CompanyPrefix):
        return await self.select_one("prefix", prefix)
