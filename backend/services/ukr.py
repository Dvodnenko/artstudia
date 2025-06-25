from typing import Optional

from backend.utils.http_client import http_session
from backend.services.shipping import ShippingService
from backend.utils.ukr import Ukr
from backend.schemas.ukr.ukr import Locality, Point
from backend.schemas.enums.shipping import Company


class UkrService(ShippingService):
    def __init__(self):
        super().__init__(
            company=Company.UKR,
            base_url=''
        )
        
    @http_session
    async def fetch_localities(self) -> Optional[list[Locality]]:
        pass
    
    @http_session
    async def fetch_points(self) -> Optional[list[Point]]:
        pass
