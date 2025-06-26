from abc import ABC, abstractmethod

from backend.utils.client import Client


class ShippingClient(Client, ABC):
    @abstractmethod
    async def fetch_localities(self):
        raise NotImplementedError()
    
    @abstractmethod
    async def fetch_points(self):
        raise NotImplementedError()
