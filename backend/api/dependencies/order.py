from typing import Annotated
import uuid

from fastapi import Depends, Path, HTTPException, status

from backend.schemas.order.order import OrderPublic
from backend.services.order import OrderService


async def service_dep():
    pass

order_service = Annotated[OrderService, Depends(service_dep)]


async def get_order_dep(service: order_service, id: uuid.UUID = Path(...)):
    pass


Orders = Annotated[OrderPublic, Depends(get_order_dep)]
