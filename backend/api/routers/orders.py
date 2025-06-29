from fastapi import APIRouter

from backend.api.dependencies.order import Orders, OrderItems, UpdatedOrdersPublic
from backend.schemas.order.order import OrderPublic, OrderItemPublic
from backend.schemas.order.exceptions import GetOrderError422, GetOrderItemError422


order_r = APIRouter(
    prefix='/orders',
    tags=['ORDERS']
)


@order_r.get('/{id}',
            summary="Gets an order",
            description="**Gets** an order from database",
            response_model=OrderPublic,
            responses={
                422: {'model': GetOrderError422}
            })
async def orders_get_hand(data: Orders):
    return data


@order_r.get('/item/{id}',
            summary="Gets an order item",
            description="**Gets** an order item from database",
            response_model=OrderItemPublic,
            responses={
                422: {'model': GetOrderItemError422}
            })
async def orders_item_get_hand(data: OrderItems):
    return data


@order_r.put('/orders/status',
            summary="Updates statuses",
            description="**Updates** statuses of orders in database",
            response_model=OrderPublic)
async def orders_item_get_hand(data: UpdatedOrdersPublic):
    return data
