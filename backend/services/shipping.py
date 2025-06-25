from abc import ABC, abstractmethod
from typing import Optional
import json

from backend.utils.http_client import HTTPClient
from backend.schemas.enums.shipping import CacheType, Company
from backend.databases.redis_manager import redis_manager


class ShippingService(HTTPClient):
    CACHE_EXPIRATION_TIME = 14400
    
    def __init__(self, base_url: str, company: Company):
        super().__init__(
            base_url=base_url
        )
        self.company = company
    
    @abstractmethod
    async def fetch_localities(self):
        pass
    
    @abstractmethod
    async def fetch_points(self):
        pass
    
    async def get_cache_data(self, type: CacheType) -> Optional[list]:
        data = await redis_manager.get_string_data(f"{self.company}-{type}-cache")
        return json.loads(data) if data else None
    
    async def get_localities(self) -> Optional[list]:
        localities = await self.get_cache_data(CacheType.LOCALITIES)
        return localities
    
    async def get_points(self) -> Optional[list]:
        points = await self.get_cache_data(CacheType.POINTS)
        return points

    async def get_cache_status(self, type: CacheType) -> Optional[int]:
        time_to_expire = await redis_manager.ttl(f"{self.company}-{type}-cache")
        if time_to_expire == -2:
            return None
        return time_to_expire
    
    async def localities_cache_status(self) -> Optional[int]:
        time = await self.get_cache_status(CacheType.LOCALITIES)
        return time
        
    async def points_cache_status(self) -> Optional[int]:
        time = await self.get_cache_status(CacheType.POINTS)
        return time

    async def cache_data(self, type: CacheType, data: list) -> None:
        data = json.dumps(data)
        await redis_manager.cache_string_data(f"{self.company}-{type}-cache", data, self.CACHE_EXPIRATION_TIME)
        
    async def cache_localities(self) -> Optional[list]:
        data = await self.get_localities()
        if data:
            return None
        data = await self.fetch_localities()
        await self.cache_data(CacheType.LOCALITIES, data)
        return data
    
    async def cache_points(self) -> Optional[list]:
        data = await self.get_points()
        if data:
            return None
        data = await self.fetch_points()
        await self.cache_data(CacheType.POINTS, data)
        return data
