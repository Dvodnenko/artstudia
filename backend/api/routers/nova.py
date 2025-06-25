from fastapi import APIRouter, HTTPException, status

from backend.api.dependencies.nova import localities, localities_status, localities_cache, points, points_status, points_cache
from backend.schemas.nova.nova import CacheStatusPublic, LocalitiesPublic, PointsPublic
from backend.schemas.nova.exceptions import CacheError400, LocalitiesCacheError400, PointsCacheError400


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
async def nova_get_localities_hand(data: localities):
    return data


@nova_r.get('/localities/cache-status',
            summary="Checks localities cache status",
            description="**Checks** 'Нова пошта' localities data cache status",
            response_model=CacheStatusPublic)
async def nova_localities_cache_status_hand(data: localities_status):
    return data
    
    
@nova_r.post('/localities/cache',
            summary="Cache localities data",
            description="**Cache** 'Нова пошта' localities data for using it in other endpoints",
            response_model=LocalitiesPublic,
            responses={
                400: {'model': CacheError400}
            })
async def nova_cache_localities_hand(data: localities_cache):
    return data


# DELIVERY POINTS

@nova_r.get('/points', 
            summary="Get all delivery points",
            description="Returns all available 'Нова пошта' delivery points with their info",
            response_model=PointsPublic,
            responses={
                400: {'model': PointsCacheError400}
            })
async def nova_get_points_hand(data: points):
    return data


@nova_r.get('/points/cache-status',
            summary="Checks delivery points cache status",
            description="**Checks** 'Нова пошта' delivery points data cache status",
            response_model=CacheStatusPublic)
async def nova_points_cache_status_hand(data: points_status):
    return data
    
    
@nova_r.post('/points/cache',
            summary="Cache delivery points data",
            description="**Cache** 'Нова пошта' delivery points data for using it in other endpoints",
            response_model=PointsPublic,
            responses={
                400: {'model': CacheError400}
            })
async def nova_cache_points_hand(data: points_cache):
    return data


# @nova_r.get('/points/department',
#             summary="Gets department delivery points",
#             description="Gets all delivery points with available department delivery from cache",
#             response_model=PointsPublic,
#             responses={
#                 400: {"model": PointsCacheError400Response}
#             }
#             )
# async def nova_get_points_department_hand(data: points_department):
#     return data


# @nova_r.get('/localities/department',
#             summary="Gets department localities",
#             description="Gets all localities with available department delivery from cache",
#             response_model=LocalitiesPublic,
#             responses={
#                 400: {"model": LocalitiesCacheError400}
#             }
#             )
# async def nova_get_localities_department_hand(data: localities_department):
#     return data


# @nova_r.get("/orders/{ttn}"
#             summary="Gets order",
#             description="Gets order "
#             )



# @nova_r.get('/get/localities/department',
#             summary="Gets department localities",
#             description="Gets only localities that have **department** available",
#             response_model=list[LocalitiesDepartment],
#             responses={
#                 400: {'model': GetLocalitiesDepartmentError400}
#             })
# async def nova_get_localities_department_hand(localities: department_localities):
#     return localities


# @nova_r.get('/get/localities/parcel-locker',             
#             summary="Gets department localities",
#             description="Gets only localities that have **department** available",
#             response_model=list[LocalitiesDepartment],
#             responses={
#                 400: {'model': GetLocalitiesParcelLockerError400}
#             })
# async def nova_get_localities_parcel_locker_hand(localities: parcel_locker_localities):
#     return localities


# @nova_r.get('/get/localities/all', 
#             summary="Get all localities",
#             description='Returns all available localities with their info',
#             response_model=LocalitiesAllPublic)
# async def get_localities_all_hand(localities: cached_localities):
#     response = {
#         'data': None,
#         'source': None
#     }
#     if localities:
#         response["data"] = json.loads(localities)
#         response["source"] = "cache"
#         return response
#     localities = await HTTPClientNOVA().fetch_localities()
#     response["data"] = localities
#     response["source"] = "api"
#     return response


# @nova_r.get('/get/cache/localities',
#             summary="Checks cache localities data",
#             description="**Checks** if there is cached localities data",
#             response_model=CachedLocalitiesPublic)
# async def nova_get_localities_cache_hand(localities: localities_expired):
#     is_cached = localities != -2
#     return {
#         "isCached": is_cached,
#         "expiredTime": localities if is_cached else 0
#     }
    
    
# @nova_r.post('/cache/localities/all',
#             summary="Cache localities data",
#             description="**Cache** localities data for using it in other endpoints",
#             response_model=list[LocalitiesPublic],
#             responses={
#                 400: {'model': CacheLocalitiesAllError400}
#             })
# async def nova_cache_localities_all_hand(localities: cached_localities):
#     if localities:
#         raise HTTPException(
#             status_code=status.HTTP_400_BAD_REQUEST,
#             detail='Data is already cached'
#             )
#     data = await HTTPClientNOVA().fetch_localities()
#     await redis_manager.cash_string_data('nova-localities', json.dumps(data), 3600 * 24)
#     return data


# @nova_r.get('/get/localities/department',
#             summary="Gets department localities",
#             description="Gets only localities that have **department** available",
#             response_model=list[LocalitiesDepartment],
#             responses={
#                 400: {'model': GetLocalitiesDepartmentError400}
#             })
# async def nova_get_localities_department_hand(localities: department_localities):
#     return localities


# @nova_r.get('/get/localities/courier',
#             summary="Gets courier localities",
#             description="Gets only localities that have **courier shipping** available",
#             response_model=list[LocalitiesCourier],
#             responses={
#                 400: {'model': GetLocalitiesCourierError400}
#             })
# async def nova_get_localities_courier_hand(localities: courier_localities):
#     return localities


# @nova_r.get('/get/localities/parcel-locker', deprecated=True)
# async def nova_get_localities_parcel_locker_hand(localities: parcel_locker_localities):
#     return localities


# @nova_r.get('/get/localities/department',
#             summary="Gets department localities",
#             description="Gets only localities that have **department** available",
#             response_model=list[LocalityDepartment],
#             responses={
#                 400: {'model': GetLocalitiesDepartmentError400}
#             })
# async def nova_get_localities_department_hand(localities: department_localities):
#     return localities


# @nova_r.get('/get/localities/parcel-locker',             
#             summary="Gets department localities",
#             description="Gets only localities that have **department** available",
#             response_model=list[LocalityDepartment],
#             responses={
#                 400: {'model': GetLocalitiesParcelLockerError400}
#             })
# async def nova_get_localities_parcel_locker_hand(localities: parcel_locker_localities):
#     return localities
