from typing import Optional
import uuid

from backend.schemas.nova.nova import Locality, Point, OrderPricePublic
from backend.schemas.enums.nova import ServiceType, CargoType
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
    
    async def check_price(
            self,
            city_sender_ref: uuid.UUID,
            city_recipient_ref: uuid.UUID,
            weight: float,
            cost: int,
            seats_amount: int = 1
        ) -> Optional[OrderPricePublic]:
        self.payload = {
            "apiKey": NOVA_API_KEY,
            "modelName": "InternetDocument",
            "calledMethod": "getDocumentPrice",
            "methodProperties": {
                "CitySender": str(city_sender_ref),
                "CityRecipient": str(city_recipient_ref),
                "Weight": str(weight),
                "ServiceType": ServiceType.WarehouseWarehouse.value,
                "Cost": str(cost),
                "CargoType": CargoType.Parcel.value,
                "SeatsAmount": seats_amount,
                "RedeliveryCalculate": {
                    "CargoType": "Money",
                    "Amount": str(cost)
                },
                "PayerType": "Recipient"
    }
        }
        data = await self.post()
        return data
    
    async def create_counterparty(self):
        pass
    
    async def get_contact(self):
        pass
    
    async def create_order(self):
        pass
