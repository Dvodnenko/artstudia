from typing import Callable, Awaitable, Type

from fastapi import Depends, HTTPException, status

from backend.utils.dependency import DependencyFactory
from backend.services.shipping import ShippingService
from backend.types.shipping import TSchemaPoints, TSchemaLocalities, TSchemaCacheStatus
from backend.schemas.enums.shipping import Company, Source


class ShippingDependencyFactory(DependencyFactory):
    def __init__(
        self,
        service_dep: Callable[[], Awaitable[ShippingService]],
        SchemaLocalities: Type[TSchemaLocalities],
        SchemaPoints: Type[TSchemaPoints],
        SchemaCacheStatus: Type[TSchemaCacheStatus],
        company: Company
        ):
        self.service_dep = service_dep
        self.SchemaLocalities = SchemaLocalities
        self.SchemaPoints = SchemaPoints
        self.SchemaCacheStatus = SchemaCacheStatus
        self.company = company
    
    def get_localities_dep(self) -> Callable[[], Awaitable[TSchemaLocalities]]:
        async def dep(service: ShippingService = Depends(self.service_dep)) -> TSchemaLocalities:
            localities = await service.get_localities()
            if not localities:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Cached data is not found. Use POST /{self.company}/localities/cache"
                )
            response = self.SchemaLocalities(
                data=localities,
                source=Source.CACHE
            )
            return response
        return dep

    def localities_cache_status_dep(self) -> Callable[[], Awaitable[TSchemaCacheStatus]]:
        async def dep(service: ShippingService = Depends(self.service_dep)) -> TSchemaCacheStatus:
            time_to_expire = await service.localities_cache_status()
            is_cached = True
            if not time_to_expire:
                is_cached = False
                time_to_expire = 0
            response = self.SchemaCacheStatus(isCached=is_cached, timeToExpire=time_to_expire)
            return response
        return dep

    def cache_localities_dep(self) -> Callable[[], Awaitable[TSchemaLocalities]]:
        async def dep(service: ShippingService = Depends(self.service_dep)) -> TSchemaLocalities:
            data = await service.cache_localities()
            if not data:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Data is already cached"
                )
            response = self.SchemaLocalities(
                data=data,
                source=Source.API
            )
            return response
        return dep

    # POINTS DEPENDENCIES

    def get_points_dep(self) -> Callable[[], Awaitable[TSchemaPoints]]:
        async def dep(service: ShippingService = Depends(self.service_dep)) -> TSchemaPoints:
            points = await service.get_points()
            if not points:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Cached data is not found. Use POST /{self.company}/points/cache"
                )
            response = self.SchemaPoints(
                data=points,
                source=Source.CACHE
            )
            return response
        return dep

    def points_cache_status_dep(self) -> Callable[[], Awaitable[TSchemaCacheStatus]]:
        async def dep(service: ShippingService = Depends(self.service_dep)) -> TSchemaCacheStatus:
            time_to_expire = await service.points_cache_status()
            is_cached = True
            if not time_to_expire:
                is_cached = False
                time_to_expire = 0
            response = self.SchemaCacheStatus(isCached=is_cached, timeToExpire=time_to_expire)
            return response
        return dep

    def cache_points_dep(self) -> Callable[[], Awaitable[TSchemaPoints]]:
        async def dep(service: ShippingService = Depends(self.service_dep)) -> TSchemaPoints:
            data = await service.cache_points()
            if not data:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Data is already cached"
                )
            response = self.SchemaPoints(
                data=data,
                source=Source.API
            )
            return response
        return dep
