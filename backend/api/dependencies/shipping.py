from typing import Callable, Awaitable, Type
import uuid

from fastapi import Depends, HTTPException, status, Query, Path

from backend.utils.dependency import DependencyFactory
from backend.services.shipping import ShippingService
from backend.types.shipping import TSchemaPointsPublic, TSchemaLocalitiesPublic, TSchemaCacheStatusPublic, TSchemaOrderBody, TSchemaOrderPublic, TSchemaOrderPriceBody, TSchemaOrderPricePublic, TSchemaOrderTrackPublic
from backend.schemas.enums.shipping import Company, Source


class ShippingDependencyFactory(DependencyFactory):
    def __init__(
        self,
        service_dep: Callable[[], Awaitable[ShippingService]],
        SchemaLocalitiesPublic: Type[TSchemaLocalitiesPublic],
        SchemaPointsPublic: Type[TSchemaPointsPublic],
        SchemaCacheStatusPublic: Type[TSchemaCacheStatusPublic],
        SchemaOrderBody: Type[TSchemaOrderBody],
        SchemaOrderPublic: Type[TSchemaOrderPublic],
        SchemaOrderPriceBody: Type[TSchemaOrderPriceBody],
        SchemaOrderPricePublic: Type[TSchemaOrderPricePublic],
        SchemaOrderTrackPublic: Type[TSchemaOrderTrackPublic],
        company: Company
        ):
        self.service_dep = service_dep
        self.SchemaLocalitiesPublic = SchemaLocalitiesPublic
        self.SchemaPointsPublic = SchemaPointsPublic
        self.SchemaCacheStatusPublic = SchemaCacheStatusPublic
        self.SchemaOrderBody = SchemaOrderBody
        self.SchemaOrderPublic = SchemaOrderPublic
        self.SchemaOrderPriceBody = SchemaOrderPriceBody
        self.SchemaOrderPricePublic = SchemaOrderPricePublic
        self.SchemaOrderTrackPublic = SchemaOrderTrackPublic
        self.company = company
    
    def get_localities_dep(self) -> Callable[[], Awaitable[TSchemaLocalitiesPublic]]:
        async def dep(service: ShippingService = Depends(self.service_dep)) -> TSchemaLocalitiesPublic:
            localities = await service.get_localities()
            if not localities:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Cached data is not found. Use POST /{self.company}/localities/cache"
                )
            response = self.SchemaLocalitiesPublic(
                data=localities,
                source=Source.CACHE
            )
            return response
        return dep

    def localities_cache_status_dep(self) -> Callable[[], Awaitable[TSchemaCacheStatusPublic]]:
        async def dep(service: ShippingService = Depends(self.service_dep)) -> TSchemaCacheStatusPublic:
            time_to_expire = await service.localities_cache_status()
            is_cached = True
            if not time_to_expire:
                is_cached = False
                time_to_expire = 0
            response = self.SchemaCacheStatusPublic(isCached=is_cached, timeToExpire=time_to_expire)
            return response
        return dep

    def cache_localities_dep(self) -> Callable[[], Awaitable[TSchemaLocalitiesPublic]]:
        async def dep(service: ShippingService = Depends(self.service_dep)) -> TSchemaLocalitiesPublic:
            data = await service.cache_localities()
            if not data:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Data is already cached"
                )
            response = self.SchemaLocalitiesPublic(
                data=data,
                source=Source.API
            )
            return response
        return dep

    # POINTS DEPENDENCIES

    def get_points_dep(self) -> Callable[[], Awaitable[TSchemaPointsPublic]]:
        async def dep(service: ShippingService = Depends(self.service_dep)) -> TSchemaPointsPublic:
            points = await service.get_points()
            if not points:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Cached data is not found. Use POST /{self.company}/points/cache"
                )
            response = self.SchemaPointsPublic(
                data=points,
                source=Source.CACHE
            )
            return response
        return dep

    def points_cache_status_dep(self) -> Callable[[], Awaitable[TSchemaCacheStatusPublic]]:
        async def dep(service: ShippingService = Depends(self.service_dep)) -> TSchemaCacheStatusPublic:
            time_to_expire = await service.points_cache_status()
            is_cached = True
            if not time_to_expire:
                is_cached = False
                time_to_expire = 0
            response = self.SchemaCacheStatusPublic(isCached=is_cached, timeToExpire=time_to_expire)
            return response
        return dep

    def cache_points_dep(self) -> Callable[[], Awaitable[TSchemaPointsPublic]]:
        async def dep(service: ShippingService = Depends(self.service_dep)) -> TSchemaPointsPublic:
            data = await service.cache_points()
            if not data:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Data is already cached"
                )
            response = self.SchemaPointsPublic(
                data=data,
                source=Source.API
            )
            return response
        return dep
    
    # ORDERS
    
    def get_order_dep(self) -> Callable[[], Awaitable[TSchemaOrderPublic]]:
        async def dep(
            service: ShippingService = Depends(self.service_dep), 
            id: uuid.UUID = Path(..., examples=["db5c88f0-391c-11dd-90d9-001a92567626"], description="deliveryId")) -> TSchemaOrderPublic:
            data = await service.get_order(id)
            if data is None:
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                    detail="Id was not found"
                )
            response = self.SchemaOrderPublic.from_orm(data)
            return response
        return dep
    
    def create_order_dep(self) -> Callable[[], Awaitable[TSchemaOrderPublic]]:
        SchemaOrderBody = self.SchemaOrderBody
        async def dep(
            body: SchemaOrderBody, 
            recaptcha_validation: None = Depends(self.verify_recaptcha_dep()),
            service: ShippingService = Depends(self.service_dep)) -> TSchemaOrderPublic:
            data = await service.create_order(body)
            if data is None:
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                    detail="Invalid data sent"
                )
            response = self.SchemaOrderPublic.from_orm(data)
            return response
        return dep
    
    def check_order_price_dep(self) -> Callable[[], Awaitable[TSchemaOrderPricePublic]]:
        SchemaOrderPriceBody = self.SchemaOrderPriceBody
        async def dep(body: SchemaOrderPriceBody, service: ShippingService = Depends(self.service_dep)) -> TSchemaOrderPricePublic:
            data = await service.check_order_price(body)
            if data is None:
                raise HTTPException(
                    detail="Invalid data sent",
                    status_code=status.HTTP_422_UNPROCESSABLE_ENTITY
                )
            cost, cost_redelivery = data
            response = self.SchemaOrderPricePublic(
                cost=cost,
                costRedelivery=cost_redelivery
            )
            return response
        return dep
    
    def track_order_dep(self) -> Callable[[], Awaitable[TSchemaOrderTrackPublic]]:
        async def dep(
            service: ShippingService = Depends(self.service_dep), 
            ttn: int = Query(..., examples=[20400048799000], description="TTN (ЕН)")) -> TSchemaOrderTrackPublic:
            data = await service.track_ttn(ttn)
            if data is None:
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                    detail="TTN was not found"
                )
            response = self.SchemaOrderTrackPublic(**data)
            return response
        return dep
