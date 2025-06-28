from typing import Optional

from sqlalchemy import select, insert

from backend.utils.repository import SQLAlchemyRepository
from backend.models.delivery_company import DeliveryCompany


class DeliveryCompanyRepository(SQLAlchemyRepository):
    model = DeliveryCompany
