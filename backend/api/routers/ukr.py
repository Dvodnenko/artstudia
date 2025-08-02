from fastapi import APIRouter

from backend.api.dependencies.ukr import Localities, LocalitiesStatus, LocalitiesCache, Points, PointsStatus, PointsCache
from backend.schemas.ukr.ukr import CacheStatusPublic, LocalitiesPublic, PointsPublic
from backend.schemas.ukr.exceptions import CacheError400, LocalitiesCacheError400, PointsCacheError400


ukr_r = APIRouter(
    tags=['UKR'],
    prefix='/ukr',
    deprecated=True
)


@ukr_r.get('/localities', 
            summary="Get all localities",
            description="Returns all available 'Укрпошта' localities with their info",
            response_model=LocalitiesPublic,
            responses={
                400: {'model': LocalitiesCacheError400}
            })
async def ukr_get_localities_hand(data: Localities):
    return data


@ukr_r.get('/localities/cache-status',
            summary="Checks localities cache status",
            description="**Checks** 'Укрпошта' localities data cache status",
            response_model=CacheStatusPublic)
async def ukr_localities_cache_status_hand(data: LocalitiesStatus):
    return data
    
    
@ukr_r.post('/localities/cache',
            summary="Cache localities data",
            description="**Cache** 'Укрпошта' localities data for using it in other endpoints",
            response_model=LocalitiesPublic,
            responses={
                400: {'model': CacheError400}
            })
async def ukr_cache_localities_hand(data: LocalitiesCache):
    return data


# DELIVERY POINTS

@ukr_r.get('/points', 
            summary="Get all delivery points",
            description="Returns all available 'Укрпошта' delivery points with their info",
            response_model=PointsPublic,
            responses={
                400: {'model': PointsCacheError400}
            })
async def ukr_get_points_hand(data: Points):
    return data


@ukr_r.get('/points/cache-status',
            summary="Checks delivery points cache status",
            description="**Checks** 'Укрпошта' delivery points data cache status",
            response_model=CacheStatusPublic)
async def ukr_points_cache_status_hand(data: PointsStatus):
    return data
    
    
@ukr_r.post('/points/cache',
            summary="Cache delivery points data",
            description="**Cache** 'Укрпошта' delivery points data for using it in other endpoints",
            response_model=PointsPublic,
            responses={
                400: {'model': CacheError400}
            })
async def ukr_cache_points_hand(data: PointsCache):
    return data
