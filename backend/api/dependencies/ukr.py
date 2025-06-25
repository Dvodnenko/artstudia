from typing import Annotated

from fastapi import Depends, HTTPException, status

from backend.schemas.ukr.ukr import CacheStatusPublic, LocalitiesPublic, PointsPublic
from backend.schemas.enums.ukr import Source
from backend.services.ukr import UkrService


# BASE DEPENDENCIES

async def service_dep() -> UkrService:
    service = UkrService()
    return service


ukr_service = Annotated[UkrService, Depends(service_dep)]


# LOCALITIES DEPENDENCIES

async def ukr_get_localities_dep(service: ukr_service) -> LocalitiesPublic:
    localities = await service.get_localities()
    if not localities:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cached data is not found. Use POST /ukr/localities/cache"
        )
    response = LocalitiesPublic(
        data=localities,
        source=Source.CACHE
    )
    return response


localities = Annotated[LocalitiesPublic, Depends(ukr_get_localities_dep)]


async def ukr_localities_cache_status_dep(service: ukr_service) -> CacheStatusPublic:
    time_to_expire = await service.localities_cache_status()
    is_cached = True
    if not time_to_expire:
        is_cached = False
        time_to_expire = 0
    response = CacheStatusPublic(isCached=is_cached, timeToExpire=time_to_expire)
    return response


localities_status = Annotated[CacheStatusPublic, Depends(ukr_localities_cache_status_dep)]


async def ukr_cache_localities_dep(service: ukr_service) -> LocalitiesPublic:
    data = await service.cache_localities()
    if not data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Data is already cached"
        )
    response = LocalitiesPublic(
        data=data,
        source=Source.API
    )
    return response


localities_cache = Annotated[LocalitiesPublic, Depends(ukr_cache_localities_dep)]


# POINTS DEPENDENCIES

async def ukr_get_points_dep(service: ukr_service) -> PointsPublic:
    points = await service.get_points()
    if not points:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cached data is not found. Use POST /ukr/points/cache"
        )
    response = PointsPublic(
        data=points,
        source=Source.CACHE
    )
    return response


points = Annotated[PointsPublic, Depends(ukr_get_points_dep)]


async def ukr_points_cache_status_dep(service: ukr_service) -> CacheStatusPublic:
    time_to_expire = await service.points_cache_status()
    is_cached = True
    if not time_to_expire:
        is_cached = False
        time_to_expire = 0
    response = CacheStatusPublic(isCached=is_cached, timeToExpire=time_to_expire)
    return response


points_status = Annotated[CacheStatusPublic, Depends(ukr_points_cache_status_dep)]


async def ukr_cache_points_dep(service: ukr_service) -> PointsPublic:
    data = await service.cache_points()
    if not data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Data is already cached"
        )
    response = PointsPublic(
        data=data,
        source=Source.API
    )
    return response


points_cache = Annotated[PointsPublic, Depends(ukr_cache_points_dep)]
