from typing import Optional

from backend.schemas.meest.meest import Locality, Point
from backend.clients.shipping import ShippingClient


class MeestClient(ShippingClient):
    def __init__(self):
        super().__init__(
            base_url=""
        )
        
    async def fetch_localities(self) -> Optional[list[Locality]]:
        pass
    
    async def fetch_points(self) -> Optional[list[Point]]:
        pass
