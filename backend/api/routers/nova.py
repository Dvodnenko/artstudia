from fastapi import APIRouter

from backend.api.dependencies.nova import Localities, LocalitiesStatus, LocalitiesCache, Points, PointsStatus, PointsCache, Orders, OrdersCreate, OrdersPrice, OrdersTrack
from backend.schemas.nova.nova import CacheStatusPublic, LocalitiesPublic, PointsPublic, OrderPublic, OrderPricePublic, OrderTrackPublic
from backend.schemas.nova.exceptions import CacheError400, LocalitiesCacheError400, PointsCacheError400, GetOrderError422, CreateOrderError422, OrderPriceError422, OrderTrackError422, CreateOrderError400


nova_r = APIRouter(
    tags=['NOVA'],
    prefix='/nova'
)


# LOCALITIES

@nova_r.get('/localities', 
            summary="Get all localities",
            description="Returns all available 'Нова пошта' localities with their info",
            response_model=LocalitiesPublic,
            responses={
                400: {'model': LocalitiesCacheError400}
            })
async def nova_get_localities_hand(data: Localities):
    return data


@nova_r.get('/localities/cache-status',
            summary="Checks localities cache status",
            description="**Checks** 'Нова пошта' localities data cache status",
            response_model=CacheStatusPublic)
async def nova_localities_cache_status_hand(data: LocalitiesStatus):
    return data
    
    
@nova_r.post('/localities/cache',
            summary="Cache localities data",
            description="**Cache** 'Нова пошта' localities data for using it in other endpoints",
            response_model=LocalitiesPublic,
            responses={
                400: {'model': CacheError400}
            })
async def nova_cache_localities_hand(data: LocalitiesCache):
    return data


# DELIVERY POINTS

@nova_r.get('/points', 
            summary="Get all delivery points",
            description="Returns all available 'Нова пошта' delivery points with their info",
            response_model=PointsPublic,
            responses={
                400: {'model': PointsCacheError400}
            })
async def nova_get_points_hand(data: Points):
    return data


@nova_r.get('/points/cache-status',
            summary="Checks delivery points cache status",
            description="**Checks** 'Нова пошта' delivery points data cache status",
            response_model=CacheStatusPublic)
async def nova_points_cache_status_hand(data: PointsStatus):
    return data
    
    
@nova_r.post('/points/cache',
            summary="Cache delivery points data",
            description="**Cache** 'Нова пошта' delivery points data for using it in other endpoints",
            response_model=PointsPublic,
            responses={
                400: {'model': CacheError400}
            })
async def nova_cache_points_hand(data: PointsCache):
    return data


# ORDERS

@nova_r.post('/orders',
            summary="Creates an order",
            description="**Creates** an order with 'Нова пошта' delivery",
            response_model=OrderPublic,
            responses={
                400: {'model': CreateOrderError400},
                422: {'model': CreateOrderError422}
            })
async def nova_orders_create_hand(data: OrdersCreate):
    return data


@nova_r.post('/orders/price',
            summary="Checks price",
            description="**Checks** price for an order with 'Нова пошта' delivery",
            response_model=OrderPricePublic,
            responses={
                422: {'model': OrderPriceError422}
            })
async def nova_orders_check_price_hand(data: OrdersPrice):
    return data


@nova_r.get('/orders/track',
            summary="Tracks shipping order",
            description="**Tracks** shipping order of 'Нова пошта' company",
            response_model=OrderTrackPublic,
            responses={
                422: {'model': OrderTrackError422}
            }
            )
async def nova_orders_tracking_hand(data: OrdersTrack):
    return data


@nova_r.get('/orders/{id}',
            summary="Gets an order",
            description="**Gets** an order with 'Нова пошта' delivery",
            response_model=OrderPublic,
            responses={
                422: {'model': GetOrderError422}
            })
async def nova_orders_get_hand(data: Orders):
    return data
