from typing import Optional
import uuid

from backend.schemas.nova.nova import Locality, Point, OrderPricePublic
from backend.schemas.enums.nova import ServiceType, CargoType, PayerType, CargoType, ServiceType, PaymentMethod
from backend.schemas.enums.order import Payment
from backend.clients.shipping import ShippingClient
from backend.config import settings


class NOVAClient(ShippingClient):
    def __init__(self):
        super().__init__(
            base_url="https://api.novaposhta.ua/v2.0/json/"
        )
        
    async def fetch_localities(self, page: int) -> Optional[list[Locality]]:
        self.payload = {
            "apiKey": settings.NOVA_API_KEY,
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
            "apiKey": settings.NOVA_API_KEY,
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
            "apiKey": settings.NOVA_API_KEY,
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
    
    async def create_counterparty(
        self,
        first_name: str,
        last_name: str,
        phone_number: str,
        city_ref: uuid.UUID
        ) -> Optional[dict]:
        self.payload = {
            "apiKey": settings.NOVA_API_KEY,
            "modelName": "Counterparty",
            "calledMethod": "save",
            "methodProperties": {
                "CounterpartyType": "PrivatePerson",
                "FirstName": first_name,
                "LastName": last_name,
                "Phone": phone_number,
                "CityRef": city_ref
            }
        }
        data = await self.post()
        return data
    
    # async def get_contact(
    #     self,
    #     counterparty_ref: uuid.UUID
    #     ) -> Optional[dict]:
    #     self.payload = {
    #         "apiKey": settings.NOVA_API_KEY,
    #         "modelName": "Counterparty",
    #         "calledMethod": "getCounterpartyContactPersons",
    #         "methodProperties": {
    #             "Ref": counterparty_ref
    #         }
    #     }
    #     data = await self.post()
    #     return data
    
    async def create_order(
        self,
        # payer_type: PayerType,
        weight: float,
        description: str,
        cost: int,
        sender: uuid.UUID,
        contact_sender: uuid.UUID,
        city_recipient: uuid.UUID,
        recipient: uuid.UUID,
        recipient_address: uuid.UUID,   
        contact_recipient: uuid.UUID,
        recipient_phone: str,
        redelivery_string: int
        ) -> Optional[dict]:
        
        
        self.payload = {
            "apiKey": settings.NOVA_API_KEY,
            "modelName": "InternetDocument",
            "calledMethod": "save",
            "methodProperties": {
                "NewAddress": "1",
                "PayerType": PayerType.Recipient,
                "PaymentMethod": PaymentMethod.Cash,
                "CargoType": CargoType.Parcel,
                # "VolumeGeneral": "0.1",
                "Weight": str(weight),
                "ServiceType": ServiceType.WarehouseWarehouse,
                "SeatsAmount": "1",
                "Description": description,
                "Cost": cost,
                "CitySender": settings.NOVA_CITY_SENDER, # CITY_REF_SENDER
                "Sender": sender, # COUNTERPARTY_REF_SENDER
                "SenderAddress": settings.NOVA_SENDER_ADDRESS, # WAREHOUSE_REF_SENDER
                "ContactSender": contact_sender, # CONTACT_PERSON_REF
                "SendersPhone": settings.NOVA_PHONE_NUMBER,
                "CityRecipient": city_recipient, # CITY_REF_RECIPIENT
                "Recipient": recipient, # COUNTERPARTY_REF_RECIPIENT
                "RecipientAddress": recipient_address, # WAREHOUSE_REF_RECIPIENT
                "ContactRecipient": contact_recipient, # CONTACT_PERSON_REF
                "RecipientsPhone": recipient_phone,
                "BackwardDeliveryData": [
                        {
                            "PayerType": PayerType.Recipient,
                            "CargoType": "Money",
                            "RedeliveryString": str(redelivery_string),
                            "RecipientBankCard": settings.NOVA_BANK_CARD
                        }]
            }
        }
        data = await self.post()
        return data
