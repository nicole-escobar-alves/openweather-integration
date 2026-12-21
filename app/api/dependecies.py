from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.infra.database.connections import get_db
from app.infra.database.repository.geocoding_repository import GeocodingRepository
from app.service.geocoding_service import GeocodingService


async def get_geocoding_service(
    db: Annotated[AsyncSession, Depends(get_db)]
) -> GeocodingService:

    repository = GeocodingRepository(db)

    return GeocodingService(repository)