from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.api.dependecies import get_geocoding_service

from app.api.schemas.geocoding_request import GeocodingRequest
from app.api.schemas.geocoding_response import GeocodingResponse
from app.service.geocoding_service import GeocodingService

router = APIRouter(
    prefix="/weather",
    tags = ["Weather"]
)

@router.get("/geocoding", response_model=list[GeocodingResponse])
async def get_geocoding(
    geocoding: Annotated[GeocodingRequest, Query()],
    service: Annotated[GeocodingService, Depends(get_geocoding_service)]
):
    return await service.get_geocoding(geocoding)
