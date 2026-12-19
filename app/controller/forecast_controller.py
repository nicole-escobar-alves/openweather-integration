from typing import Annotated

from fastapi import APIRouter, Query
from app.infra.external.open_meteo_client import get_forecast
from app.service.external_service import ExternalService

from app.domain.model.geocoding import Geocoding

router = APIRouter(
    prefix="/weather",
    tags = ["Weather"]
)

@router.get("/forecast")
async def weather():
    return await get_forecast()

@router.get("/geocoding")
async def get_geocoding(geocoding: Annotated[Geocoding, Query()]):
    return await ExternalService.get_geocoding(geocoding)