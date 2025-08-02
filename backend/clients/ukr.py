from typing import Optional

from backend.schemas.ukr.ukr import Locality, Point
from backend.clients.shipping import ShippingClient


class UkrClient(ShippingClient):
    def __init__(self):
        super().__init__(
            base_url="https://api.ukrposhta.ua/v2/"
        )
        
    async def fetch_localities(self) -> Optional[list[Locality]]:
        pass
    
    async def fetch_points(self) -> Optional[list[Point]]:
        pass
