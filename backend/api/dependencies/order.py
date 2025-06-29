from typing import Annotated
import uuid

from fastapi import Depends, Path, HTTPException, status

from backend.schemas.order.order import OrderPublic, OrderItemPublic, UpdatedOrdersPublic
from backend.services.order import OrderService
from backend.repositories.order import OrderRepository
from backend.repositories.order_item import OrderItemRepository
from backend.api.dependencies.db import Session_dp
from backend.api.dependencies.nova import service_dep as nova_service_dep


async def service_dep(session: Session_dp) -> OrderService:
    service = OrderService(
        session=session, 
        order_repo=OrderRepository,
        order_item_repo=OrderItemRepository
        )
    return service

order_service = Annotated[OrderService, Depends(service_dep)]


async def get_order_dep(
    service: order_service, 
    id: uuid.UUID = Path(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"])) -> OrderPublic:
    data = await service.get_order(id)
    if data is None:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Id was not found"
        )
    response = OrderPublic(data)
    return response


Orders = Annotated[OrderPublic, Depends(get_order_dep)]


async def get_order_item_dep(
    service: order_service,
    id: uuid.UUID = Path(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"])) -> OrderItemPublic:
    data = await service.get_order_item(id)
    if data is None:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Id was not found"
        )
    return data


OrderItems = Annotated[OrderItemPublic, Depends(get_order_item_dep)]


async def update_order_statuses(
    service: order_service,
    nova_service = Depends(nova_service_dep)
    ) -> UpdatedOrdersPublic:
    pass


UpdatedOrders = Annotated[UpdatedOrdersPublic, Depends(update_order_statuses)]
