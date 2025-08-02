from fastapi import APIRouter

from backend.api.dependencies.order import Orders, Order, OrderItems, UpdatedOrders
from backend.schemas.order.order import OrdersPublic, OrderPublic, OrderItemsPublic, UpdatedOrdersPublic
from backend.schemas.order.exceptions import GetOrderError422, GetOrderItemsError422


order_r = APIRouter(
    prefix='/orders',
    tags=['ORDERS']
)


@order_r.get('/',
            summary="Gets orders",
            description="**Gets** all orders from database",
            response_model=OrdersPublic)
async def orders_get_hand(data: Orders):
    return data


@order_r.get('/{id}',
            summary="Gets an order",
            description="**Gets** an order from database",
            response_model=OrderPublic,
            responses={
                422: {'model': GetOrderError422}
            })
async def orders_get_hand(data: Order):
    return data


@order_r.get('/item/{orderId}',
            summary="Gets an order item",
            description="**Gets** an order item from database",
            response_model=OrderItemsPublic,
            responses={
                422: {'model': GetOrderItemsError422}
            })
async def orders_item_get_hand(data: OrderItems):
    return data


@order_r.put('/status',
            summary="Updates statuses",
            description="**Updates** statuses of orders in database",
            response_model=UpdatedOrdersPublic)
async def orders_update_statuses_hand(data: UpdatedOrders):
    return data
