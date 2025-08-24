import uuid
import os
from typing import Union

from redis import asyncio as aioredis
from fastapi import HTTPException, status


class RedisManager:
    '''
    This is `Redis` database manager. Here you can see different classes those are used in this project to `initialize`,
    `connect`, `close` database and get `database session`.
    '''
    
    def __init__(self):
        self._engine: aioredis.Redis | None = None


    def init(self):
        redis_host = os.getenv('REDIS_HOST', 'localhost')
        redis_port = os.getenv('REDIS_PORT', '6379')
        redis_url = f'redis://{redis_host}:{redis_port}'
        self._engine = aioredis.from_url(redis_url)


    async def add_photo(self, type: str, id: uuid.UUID, photo: str) -> None:
        '''
        Adding provided photo (in str (hex)) into `Redis` database.

        Return -> `Picture id` (in Redis)
        '''

        await self._engine.set(f'{type}:{id}:image', photo)

        return None


    async def get_photo(self, type: str, id: uuid.UUID):
        photo: str = await self._engine.get(f'{type}:{id}:image')

        return photo
    
    async def delete_photo(self, type: str, id: uuid.UUID):
        await self._engine.delete(f'{type}:{id}:image')
    
    async def clear_all(self):
        'CLEAR'

        await self._engine.flushdb(asynchronous=False)
        
    async def get_string_data(self, key: str) -> Union[None, str, dict, list]:
        data = await self._engine.get(key)
        return data.decode() if data else data
        
    async def cache_string_data(self, key: str, data: str, expired: int = 60) -> None:
        await self._engine.set(key, data)
        await self._engine.expire(key, expired)
        
    async def ttl(self, key: str):
        time = await self._engine.ttl(key)
        return time

redis_manager = RedisManager()
