from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession

from backend.utils.client import http_session
from backend.services.shipping import ShippingService
from backend.clients.ukr import UkrClient
from backend.utils.ukr import UkrUtil
from backend.schemas.ukr.ukr import Locality, Point
from backend.schemas.enums.shipping import Company


class UkrService(ShippingService):
    def __init__(self, session: AsyncSession):
        super().__init__(
            company=Company.UKR,
            client=UkrClient,
            util=UkrUtil
        )
        self.session = session
    
    @http_session
    async def get_all_localities(self) -> Optional[list[Locality]]:
        pass
    
    @http_session
    async def get_all_points(self) -> Optional[list[Point]]:
        pass
