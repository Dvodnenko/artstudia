from typing import Optional

from backend.schemas.nova.nova import Locality, Point
from backend.clients.shipping import ShippingClient
from backend.config import NOVA_API_KEY


class NOVAClient(ShippingClient):
    def __init__(self):
        super().__init__(
            base_url="https://api.novaposhta.ua/v2.0/json/"
        )
        
    async def fetch_localities(self, page: int) -> Optional[list[Locality]]:
        self.payload = {
            "apiKey": NOVA_API_KEY,
            "modelName": "AddressGeneral",
            "calledMethod": "getCities",
            "methodProperties": {
                "Page": str(page) # limit 71
            }
        }
        data = await self.post()
        return data
    
    async def fetch_points(self, page: int) -> Optional[list[Point]]:
        self.payload = {
            "apiKey": NOVA_API_KEY,
            "modelName": "AddressGeneral",
            "calledMethod": "getWarehouses",
            "methodProperties": {
                "Page": str(page) # limit 81
            }
        }
        data = await self.post()
        return data
