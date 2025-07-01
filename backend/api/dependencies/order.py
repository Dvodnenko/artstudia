from typing import Annotated, Optional
import uuid

from fastapi import Depends, Path, HTTPException, status, Query

from backend.schemas.order.order import OrderPublic, UpdatedOrdersPublic, OrderItemsPublic
from backend.services.order import OrderService
from backend.repositories.order import OrderRepository
from backend.repositories.order_item import OrderItemRepository
from backend.repositories.delivery_company import DeliveryCompanyRepository
from backend.api.dependencies.db import Session_dp
from backend.api.dependencies.nova import service_dep as nova_service_dep


async def service_dep(session: Session_dp) -> OrderService:
    service = OrderService(
        session=session, 
        order_repo=OrderRepository,
        order_item_repo=OrderItemRepository,
        delivery_company_repo=DeliveryCompanyRepository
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
    response = OrderPublic.model_validate(data[0], from_attributes=True)
    response.prefix = data[1]
    return response


Orders = Annotated[OrderPublic, Depends(get_order_dep)]


async def get_order_items_dep(
    service: order_service,
    id: uuid.UUID = Path(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"]),
    page: Optional[int] = Query(None, examples=[1], ge=1)) -> OrderItemsPublic:
    data = await service.get_order_items(id, page)
    if data is None:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Id was not found"
        )
    response = OrderItemsPublic(**data)
    return response


OrderItems = Annotated[OrderItemsPublic, Depends(get_order_items_dep)]


async def update_order_statuses(
    service: order_service,
    nova_service = Depends(nova_service_dep)
    ) -> UpdatedOrdersPublic:
    pass


UpdatedOrders = Annotated[UpdatedOrdersPublic, Depends(update_order_statuses)]
