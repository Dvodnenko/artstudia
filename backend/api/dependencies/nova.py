from typing import Annotated, Optional
import json

from fastapi import Depends, HTTPException, status

from backend.schemas.nova.nova import CacheStatusPublic, LocalitiesPublic, PointsPublic
from backend.schemas.enums.nova import Source
from backend.services.nova import NOVAService


# BASE DEPENDENCIES

async def service_dep() -> NOVAService:
    service = NOVAService()
    return service


nova_service = Annotated[NOVAService, Depends(service_dep)]


# LOCALITIES DEPENDENCIES

async def nova_get_localities_dep(service: nova_service) -> LocalitiesPublic:
    localities = await service.get_localities()
    if not localities:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cached data is not found. Use POST /nova/localities/cache"
        )
    response = LocalitiesPublic(
        data=localities,
        source=Source.CACHE
    )
    return response


localities = Annotated[LocalitiesPublic, Depends(nova_get_localities_dep)]


async def nova_localities_cache_status_dep(service: nova_service) -> CacheStatusPublic:
    time_to_expire = await service.localities_cache_status()
    is_cached = True
    if not time_to_expire:
        is_cached = False
        time_to_expire = 0
    response = CacheStatusPublic(isCached=is_cached, timeToExpire=time_to_expire)
    return response


localities_status = Annotated[CacheStatusPublic, Depends(nova_localities_cache_status_dep)]


async def nova_cache_localities_dep(service: nova_service) -> LocalitiesPublic:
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


localities_cache = Annotated[LocalitiesPublic, Depends(nova_cache_localities_dep)]


# POINTS DEPENDENCIES

async def nova_get_points_dep(service: nova_service) -> PointsPublic:
    points = await service.get_points()
    if not points:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cached data is not found. Use POST /nova/points/cache"
        )
    response = PointsPublic(
        data=points,
        source=Source.CACHE
    )
    return response


points = Annotated[PointsPublic, Depends(nova_get_points_dep)]


async def nova_points_cache_status_dep(service: nova_service) -> CacheStatusPublic:
    time_to_expire = await service.points_cache_status()
    is_cached = True
    if not time_to_expire:
        is_cached = False
        time_to_expire = 0
    response = CacheStatusPublic(isCached=is_cached, timeToExpire=time_to_expire)
    return response


points_status = Annotated[CacheStatusPublic, Depends(nova_points_cache_status_dep)]


async def nova_cache_points_dep(service: nova_service) -> PointsPublic:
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


points_cache = Annotated[PointsPublic, Depends(nova_cache_points_dep)]



# TEMPLATES


# async def nova_get_points_department_dep():
#     pass


# points_department = Annotated[PointsPublic, Depends(nova_get_points_department_dep)]


# async def nova_get_localities_department_dep():
#     pass


# localities_department = Annotated[LocalitiesPublic, Depends(nova_get_localities_department_dep)]

# async def get_department_localities():
#     data = await NOVA().department_localites()
#     return data


# async def get_courier_localities(): 
#     data = await NOVA().courier_localities()
#     return data


# async def get_parcel_locker_localities():
#     # data = await HTTPClientNOVA().get_parcel_locker_localites()
#     # await check_data(data)
#     # return data
#     pass


# department_localities = Annotated[dict, Depends(get_department_localities)]
# courier_localities = Annotated[dict, Depends(get_courier_localities)]
# parcel_locker_localities = Annotated[dict, Depends(get_parcel_locker_localities)]


# async def localities_cache() -> Optional[str]:
#     data = await redis_manager.get_cached_string_data('nova-localities')
#     return data


# async def localities_expired_time() -> int:
#     time_to_expire = await redis_manager.ttl('nova-localities')
#     return time_to_expire
    

# cached_localities = Annotated[Optional[str], Depends(localities_cache)]
# localities_expired = Annotated[int, Depends(localities_expired_time)]
