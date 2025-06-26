from typing import Optional

from backend.utils.client import http_session
from backend.services.shipping import ShippingService
from backend.clients.nova import NOVAClient
from backend.utils.nova import NOVAUtil
from backend.schemas.nova.nova import Locality, Point
from backend.schemas.enums.shipping import Company


class NOVAService(ShippingService):
    def __init__(self):
        super().__init__(
            company=Company.NOVA,
            client=NOVAClient,
            util=NOVAUtil
        )
    
    @http_session
    async def get_all_localities(self) -> Optional[list[Locality]]:
        data = []
        for page in range(1, 72):
            d = await self.client.fetch_localities(page)
            if d:
                clean_data = self.util.process_locality_data(d)
                data.extend(clean_data)
                continue
            return None
        return data
    
    @http_session
    async def get_all_points(self) -> Optional[list[Point]]:
        data = []
        for page in range(1, 82):
            d = await self.client.fetch_points(page)
            if d:
                clean_data = self.util.process_point_data(d)
                data.extend(clean_data)
                continue
            return None
        return data
