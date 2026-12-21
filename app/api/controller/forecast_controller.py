from typing import Annotated

from app.api.schemas.forecast_request import ForecastRequest
from app.api.schemas.forecast_response import ForecastResponse
from fastapi import APIRouter, Depends, Query

from app.api.dependecies import get_weather_forecast_service

from app.service.forecast_service import WeatherForecastService

router = APIRouter(
    prefix="/weather",
    tags = ["Weather"]
)

@router.get("/weather_forecast", response_model=list[ForecastResponse])
async def get_forecast(
    forecast: Annotated[ForecastRequest, Query()],
    service: Annotated[WeatherForecastService, Depends(get_weather_forecast_service)]
):
    return await service.get_weather_forecast(forecast)