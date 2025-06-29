from typing import Annotated

from fastapi import Depends

from backend.api.dependencies.shipping import ShippingDependencyFactory
from backend.schemas.enums.shipping import Company
from backend.schemas.nova.nova import CacheStatusPublic, LocalitiesPublic, PointsPublic, OrderPublic, OrderPricePublic, OrderTrackPublic, OrderBody, OrderPriceBody
from backend.services.nova import NOVAService
from backend.repositories import OrderRepository, OrderItemRepository, NovaOrderRepository, DeliveryCompanyRepository
from backend.api.dependencies.db import Session_dp


# SERVICE DEPENDENCY

async def service_dep(session: Session_dp) -> NOVAService:
    return NOVAService(
        session=session,
        order_repo=OrderRepository,
        order_item_repo=OrderItemRepository,
        nova_order_repo=NovaOrderRepository,
        delivery_company_repo=DeliveryCompanyRepository
    )


dependencies = ShippingDependencyFactory(
    service_dep=service_dep,
    SchemaLocalitiesPublic=LocalitiesPublic,
    SchemaPointsPublic=PointsPublic,
    SchemaCacheStatusPublic=CacheStatusPublic,
    SchemaOrderBody=OrderBody,
    SchemaOrderPublic=OrderPublic,
    SchemaOrderPriceBody=OrderPriceBody,
    SchemaOrderPricePublic=OrderPricePublic,
    SchemaOrderTrackPublic=OrderTrackPublic,
    company=Company.NOVA
)


# LOCALITIES

Localities = Annotated[LocalitiesPublic, Depends(dependencies.get_localities_dep())]
LocalitiesStatus = Annotated[CacheStatusPublic, Depends(dependencies.localities_cache_status_dep())]
LocalitiesCache = Annotated[LocalitiesPublic, Depends(dependencies.cache_localities_dep())]


# POINTS

Points = Annotated[PointsPublic, Depends(dependencies.get_points_dep())]
PointsStatus = Annotated[CacheStatusPublic, Depends(dependencies.points_cache_status_dep())]
PointsCache = Annotated[PointsPublic, Depends(dependencies.cache_points_dep())]


# ORDERS

Orders = Annotated[OrderPublic, Depends(dependencies.get_order_dep())]
OrdersCreate = Annotated[OrderPublic, Depends(dependencies.create_order_dep())]
OrdersPrice = Annotated[OrderPricePublic, Depends(dependencies.check_order_price_dep())]
OrdersTrack = Annotated[OrderTrackPublic, Depends(dependencies.track_order_dep())]
