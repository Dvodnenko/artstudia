from typing import Optional
from functools import wraps

from aiohttp import ClientSession


class HTTPClient:
    def __init__(
        self, 
        base_url: str, 
        endpoint='', 
        params: Optional[dict] = None,
        payload: Optional[dict] = None
        ):
        self.base_url = base_url
        self.endpoint = endpoint
        self.params = params
        self.payload = payload
        
    async def open_session(self):
        self.session = ClientSession(
            base_url=self.base_url
        )

    async def close_session(self):
        await self.session.close()


def http_session(func):
    @wraps(func)
    async def wrapper(self, *args, **kwargs):
        await self.open_session()
        try:
            return await func(self, *args, **kwargs)
        finally:
            await self.close_session()
    return wrapper
