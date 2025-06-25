from typing import Annotated

from fastapi import Depends

from backend.api.dependencies.shipping import ShippingDependencyFactory
from backend.schemas.enums.shipping import Company
from backend.schemas.nova.nova import CacheStatusPublic, LocalitiesPublic, PointsPublic
from backend.services.nova import NOVAService


# SERVICE DEPENDENCY

async def service_dep() -> NOVAService:
    return NOVAService()


dependencies = ShippingDependencyFactory(
    service_dep=service_dep,
    SchemaLocalities=LocalitiesPublic,
    SchemaPoints=PointsPublic,
    SchemaCacheStatus=CacheStatusPublic,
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
