from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession

from backend.utils.client import http_session
from backend.services.shipping import ShippingService
from backend.clients.meest import MeestClient
from backend.utils.meest import MeestUtil
from backend.schemas.meest.meest import Locality, Point
from backend.schemas.enums.shipping import Company


class MeestService(ShippingService):
    def __init__(self, session: AsyncSession):
        super().__init__(
            company=Company.MEEST,
            client=MeestClient,
            util=MeestUtil
        )
        self.session = session
    
    @http_session
    async def get_all_localities(self) -> Optional[list[Locality]]:
        pass
    
    @http_session
    async def get_all_points(self) -> Optional[list[Point]]:
        pass
