from typing import Optional
import json

from backend.utils.http_client import HTTPClient
from backend.utils.nova import NOVA
from backend.schemas.nova.nova import Locality, Point, CacheStatusPublic
from backend.schemas.enums.nova import CacheType
from backend.config import NOVA_API_KEY
from backend.databases.redis_manager import redis_manager


class NOVAService(HTTPClient):
    def __init__(self):
        super().__init__(
            base_url='https://api.novaposhta.ua/v2.0/json/'
        )
        self.endpoint = ''
        
    async def fetch_localities(self) -> Optional[list[Locality]]:
        await self.open_session()
        self.payload = {
            "apiKey": NOVA_API_KEY,
            "modelName": "AddressGeneral",
            "calledMethod": "getCities",
            "methodProperties": {
                "Page": "71" # limit
            }
        }
        worker = NOVA()
        data = []
        for page in range(1, 72):
            # print(page)
            self.payload["methodProperties"]["Page"] = str(page)
            async with self.session.post(url=self.endpoint, json=self.payload) as response:
                if response.status == 200:
                    d = await response.json()
                    clean_data = worker.process_locality_data(d)
                    data.extend(clean_data)
                else:
                    await self.close_session()
                    return None
        await self.close_session()
        return data
    
    async def fetch_points(self) -> Optional[list[Point]]:
        await self.open_session()
        self.payload = {
            "apiKey": NOVA_API_KEY,
            "modelName": "AddressGeneral",
            "calledMethod": "getWarehouses",
            "methodProperties": {
                "Page": 81 # limit
            }
        }
        worker = NOVA()
        data = []
        for page in range(1, 82):
            # print(page)
            self.payload["methodProperties"]["Page"] = page
            async with self.session.post(url=self.endpoint, json=self.payload) as response:
                if response.status == 200:
                    d = await response.json()
                    clean_data = worker.process_point_data(d)
                    data.extend(clean_data)
                else:
                    await self.close_session()
                    return None
        await self.close_session()
        return data
    
    @staticmethod
    async def get_cache_data(type: CacheType) -> Optional[list]:
        data = await redis_manager.get_string_data(f"nova-{type}-cache")
        return json.loads(data) if data else None
    
    async def get_localities(self) -> Optional[list[Locality]]:
        localities = await self.get_cache_data(CacheType.LOCALITIES)
        return localities
    
    async def get_points(self) -> Optional[list[Point]]:
        points = await self.get_cache_data(CacheType.POINTS)
        return points
    
    @staticmethod
    async def get_cache_status(type: CacheType) -> Optional[int]:
        time_to_expire = await redis_manager.ttl(f"nova-{type}-cache")
        if time_to_expire == -2:
            return None
        return time_to_expire
    
    async def localities_cache_status(self) -> Optional[int]:
        time = await self.get_cache_status(CacheType.LOCALITIES)
        return time
        
    async def points_cache_status(self) -> Optional[int]:
        time = await self.get_cache_status(CacheType.POINTS)
        return time
    
    @staticmethod
    async def cache_data(type: CacheType, data: list) -> None:
        data = json.dumps(data)
        await redis_manager.cache_string_data(f"nova-{type}-cache", data, 14400)
        
    async def cache_localities(self) -> Optional[list[Locality]]:
        data = await self.get_localities()
        if data:
            return None
        data = await self.fetch_localities()
        await self.cache_data(CacheType.LOCALITIES, data)
        return data
    
    async def cache_points(self) -> Optional[list[Point]]:
        data = await self.get_points()
        if data:
            return None
        data = await self.fetch_points()
        await self.cache_data(CacheType.POINTS, data)
        return data
        
        

# TEMPLATE

# class HTTPClientNOVA(HTTPClient):
#     def __init__(self):
#         super().__init__(
#             base_url='https://api.novaposhta.ua/v2.0/json/'
#         )
#         self.endpoint = ''
        
#     async def fetch_localities(self) -> Union[list, bool]:
#         self.payload = {
#             "apiKey": NOVA_API_KEY,
#             "modelName": "Address",
#             "calledMethod": "getSettlements",
#             "methodProperties": {
#             "Page": "1"
#             }
#         }
#         worker = NOVA()
#         template = worker.get_template()
#         data = []
#         for page in range(1, 181):
#             # print(page)
#             self.payload["methodProperties"]["Page"] = page
#             async with self.session.post(url=self.endpoint, json=self.payload) as response:
#                 if response.status == 200:
#                     d = await response.json()
#                     d = d["data"]
#                     for request_data in d:
#                         locality_type = request_data["SettlementTypeDescription"]
#                         locality_data = dict()
#                         title = request_data["DescriptionTranslit"]
#                         locality_type_short = template[f's-{locality_type}']
#                         region = request_data["AreaDescriptionTranslit"]
#                         district = request_data["RegionsDescriptionTranslit"]
                        
#                         locality_data["id"] = request_data["Ref"]
#                         locality_data["title"] = title
#                         # locality_data['nativeTitle'] = request_data["Description"]
#                         locality_data['localityTypeNative'] = locality_type
#                         locality_data["localityType"] = template[locality_type]
#                         locality_data["localityTypeShort"] = locality_type_short
#                         locality_data["region"] = region
#                         locality_data["district"] = district
#                         locality_data["department"] = int(request_data["Warehouse"]) == 1
#                         locality_data["courier"] = request_data["AddressDeliveryAllowed"] == True
#                         locality_data["fullTitle"] = worker.full_title(
#                             locality_type_short=locality_type_short,
#                             title=title,
#                             region=region,
#                             district=district
#                         )
#                         data.append(locality_data)
#                 else:
#                     raise HTTPException(
#                         status_code=status.HTTP_400_BAD_REQUEST,
#                         detail='NOVA api error'
#                     )
#         await self.close_session()
#         if not data:
#             raise HTTPException(
#                 status_code=status.HTTP_400_BAD_REQUEST,
#                 detail='NOVA api error'
#             )
#         return data
    
#     async def fetch_departments(self, locality_ref: str) -> Union[list, bool]:
#         # self.payload = {
#         #     "apiKey": NOVA_API_KEY,
#         #     "modelName": "AddressGeneral",
#         #     "calledMethod": "getStreet",
#         #     "methodProperties": {
#         #         "CityRef" : "e718a680-4b33-11e4-ab6d-005056801329",
#         #         "FindByString" : "Київ",
#         #         "Page" : "1"
#         #     }
#         # }
#         self.payload={
#             "apiKey": NOVA_API_KEY,
#             "modelName": "AddressGeneral",
#             "calledMethod": "getWarehouses",
#             "methodProperties": {
#                 "FindByString": "Київ"
#                 # "CityName" : "Київ",
#                 # "CityRef" : "e718a680-4b33-11e4-ab6d-005056801329",
#                 # "Page" : "1",
#                 # "Limit" : "50",
#                 # "Language" : "UA",
#                 # "TypeOfWarehouseRef" : "e718a680-4b33-11e4-ab6d-005056801329",
#                 # "WarehouseId" : "151"
#                 }
#             }
#         async with self.session.post(url=self.endpoint, json=self.payload) as response:
#             if response.status == 200:
#                 data = await response.json()
#             else:
#                 await self.close_session()
#                 raise HTTPException(
#                     status_code=status.HTTP_400_BAD_REQUEST,
#                     detail='NOVA api error'
#                 )
#             await self.close_session()
#             return data
            
# import asyncio

# async def main():                                         
#     data = await HTTPClientNOVA().fetch_departments('e718a680-4b33-11e4-ab6d-005056801329')
#     print(data)
    
    
# print(asyncio.run(main()))


#EXAMPLE RESPONSE
#  {
#       "Ref": "0db916d8-4b3a-11e4-ab6d-005056801329",
#       "SettlementType": "563ced13-f210-11e3-8c4a-0050568002cf",
#       "Latitude": "47.323626000000000",
#       "Longitude": "31.706945000000000",
#       "Description": "Андріївка",
#       "DescriptionRu": "Андреевка",
#       "DescriptionTranslit": "Andriivka",
#       "SettlementTypeDescription": "село",
#       "SettlementTypeDescriptionRu": "село",
#       "SettlementTypeDescriptionTranslit": "selo",
#       "Region": "e4acbd17-4b33-11e4-ab6d-005056801329",
#       "RegionsDescription": "Миколаївський",
#       "RegionsDescriptionRu": "Николаевский р-н",
#       "RegionsDescriptionTranslit": "Mykolaivskyi",
#       "Area": "dcaaddd7-4b33-11e4-ab6d-005056801329",
#       "AreaDescription": "Миколаївська",
#       "AreaDescriptionRu": "Николаевская область",
#       "AreaDescriptionTranslit": "Mykolaivska",
#       "Index1": "57104",
#       "Index2": "57104",
#       "IndexCOATSU1": "4824286010",
#       "Delivery1": "",
#       "Delivery2": "",
#       "Delivery3": "",
#       "Delivery4": "",
#       "Delivery5": "",
#       "Delivery6": "",
#       "Delivery7": "",
#       "SpecialCashCheck": 1,
#       "RadiusHomeDelivery": "500",
#       "RadiusExpressPickUp": "500",
#       "RadiusDrop": "500",
#       "Warehouse": "0",
#       "AddressDeliveryAllowed": true
#     },

