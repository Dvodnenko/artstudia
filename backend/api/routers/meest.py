from fastapi import APIRouter

from backend.api.dependencies.meest import Localities, LocalitiesStatus, LocalitiesCache, Points, PointsStatus, PointsCache
from backend.schemas.meest.meest import CacheStatusPublic, LocalitiesPublic, PointsPublic
from backend.schemas.meest.exceptions import CacheError400, LocalitiesCacheError400, PointsCacheError400


meest_r = APIRouter(
    tags=['MEEST'],
    prefix='/meest',
    deprecated=True
)


# LOCALITIES

@meest_r.get('/localities', 
            summary="Get all localities",
            description="Returns all available 'Meest пошта' localities with their info",
            response_model=LocalitiesPublic,
            responses={
                400: {'model': LocalitiesCacheError400}
            })
async def nova_get_localities_hand(data: Localities):
    return data


@meest_r.get('/localities/cache-status',
            summary="Checks localities cache status",
            description="**Checks** 'Meest пошта' localities data cache status",
            response_model=CacheStatusPublic)
async def nova_localities_cache_status_hand(data: LocalitiesStatus):
    return data
    
    
@meest_r.post('/localities/cache',
            summary="Cache localities data",
            description="**Cache** 'Meest пошта' localities data for using it in other endpoints",
            response_model=LocalitiesPublic,
            responses={
                400: {'model': CacheError400}
            })
async def nova_cache_localities_hand(data: LocalitiesCache):
    return data


# DELIVERY POINTS

@meest_r.get('/points', 
            summary="Get all delivery points",
            description="Returns all available 'Meest пошта' delivery points with their info",
            response_model=PointsPublic,
            responses={
                400: {'model': PointsCacheError400}
            })
async def nova_get_points_hand(data: Points):
    return data


@meest_r.get('/points/cache-status',
            summary="Checks delivery points cache status",
            description="**Checks** 'Meest пошта' delivery points data cache status",
            response_model=CacheStatusPublic)
async def nova_points_cache_status_hand(data: PointsStatus):
    return data
    
    
@meest_r.post('/points/cache',
            summary="Cache delivery points data",
            description="**Cache** 'Meest пошта' delivery points data for using it in other endpoints",
            response_model=PointsPublic,
            responses={
                400: {'model': CacheError400}
            })
async def nova_cache_points_hand(data: PointsCache):
    return data
