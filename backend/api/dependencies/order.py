from typing import Annotated, Optional
import uuid

from fastapi import Depends, Path, HTTPException, status, Query

from backend.schemas.order.order import OrdersPublic, OrderPublic, UpdatedOrdersPublic, OrderItemsPublic, OrderItemPublic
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


async def get_orders_dep(
    service: order_service,
    page: Optional[int] = Query(None, examples=[1], ge=1, description="Pagination page")) -> OrdersPublic:
    data, prefix_data = await service.get_orders(page)
    # if not data:
    #     raise HTTPException(
    #         status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
    #         detail="Invalid data sent"
    #     )
    d = data.get("data")
    if d:
        clean_data = []
        for item, prefix in zip(d, prefix_data):
            r = OrderPublic.model_validate(item, from_attributes=True)
            r.prefix = prefix
            clean_data.append(r)
        data["data"] = clean_data
    response = OrdersPublic(**data)
    return response
    
Orders = Annotated[OrdersPublic, Depends(get_orders_dep)]


async def get_order_dep(
    service: order_service, 
    id: uuid.UUID = Path(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"], description="id")) -> OrderPublic:
    data = await service.get_order(id)
    if data is None:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Id was not found"
        )
    response = OrderPublic.model_validate(data[0], from_attributes=True)
    response.prefix = data[1]
    return response

Order = Annotated[OrderPublic, Depends(get_order_dep)]


async def get_order_items_dep(
    service: order_service,
    orderId: uuid.UUID = Path(..., examples=["fc5f1e3c-928e-11e9-898c-005056b24375"], description="orderId"),
    page: Optional[int] = Query(None, examples=[1], ge=1, description="Pagination page")) -> OrderItemsPublic:
    data = await service.get_order_items(orderId, page)
    if not data.get("data"):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Id was not found"
        )
    clean_data = [OrderItemPublic.model_validate(item, from_attributes=True) for item in data["data"]]
    data["data"] = clean_data
    response = OrderItemsPublic(**data)
    return response

OrderItems = Annotated[OrderItemsPublic, Depends(get_order_items_dep)]


async def update_order_statuses(
    service: order_service,
    nova_service = Depends(nova_service_dep)
    ) -> UpdatedOrdersPublic:
    orders, _ = await service.get_orders()
    nova_updated_orders_count = await nova_service.update_statuses(orders)
    # OTHER DELIVERY COMPANIES CALLS
    total_updates_count = nova_updated_orders_count
    # updated_orders, prefix_data = await service.get_orders()
    # clean_data = []
    # for item, prefix in zip(updated_orders["data"], prefix_data):
    #     r = OrderPublic.model_validate(item, from_attributes=True)
    #     r.prefix = prefix
    #     clean_data.append(r)
    response = UpdatedOrdersPublic(
        # data=clean_data,
        novaOrderUpdatesCount=nova_updated_orders_count,
        orderUpdatesCount=total_updates_count
    )
    return response

UpdatedOrders = Annotated[UpdatedOrdersPublic, Depends(update_order_statuses)]
