from fastapi import APIRouter

from backend.api.dependencies.order import Orders
from backend.schemas.order.order import OrderPublic
from backend.schemas.order.exceptions import GetOrderError422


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
