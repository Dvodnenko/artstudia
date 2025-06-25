from typing import Optional
import json

from backend.utils.http_client import HTTPClient
from backend.utils.ukr import Ukr
from backend.schemas.ukr.ukr import Locality, Point
from backend.schemas.enums.ukr import CacheType
from backend.databases.redis_manager import redis_manager


class UkrService(HTTPClient):
    def __init__(self):
        super().__init__(
            base_url=''
        )
        
    async def fetch_localities(self) -> Optional[list[Locality]]:
        await self.open_session()
        await self.close_session()
    
    async def fetch_points(self) -> Optional[list[Point]]:
        await self.open_session()
        await self.close_session()
    
    @staticmethod
    async def get_cache_data(type: CacheType) -> Optional[list]:
        data = await redis_manager.get_string_data(f"ukr-{type}-cache")
        return json.loads(data) if data else None
    
    async def get_localities(self) -> Optional[list[Locality]]:
        localities = await self.get_cache_data(CacheType.LOCALITIES)
        return localities
    
    async def get_points(self) -> Optional[list[Point]]:
        points = await self.get_cache_data(CacheType.POINTS)
        return points
    
    @staticmethod
    async def get_cache_status(type: CacheType) -> Optional[int]:
        time_to_expire = await redis_manager.ttl(f"ukr-{type}-cache")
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
        await redis_manager.cache_string_data(f"ukr-{type}-cache", data, 14400)
        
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
