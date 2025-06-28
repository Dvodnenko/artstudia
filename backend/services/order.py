from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession

from backend.utils.service import Service
from backend.utils.repository import Repository


class OrderService(Service):
    def __init__(self, session: AsyncSession, order_repo: Repository):
        self.session = session
        self.user_repo = user_repo
