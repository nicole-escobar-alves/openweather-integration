from typing import Annotated

from fastapi import APIRouter, Query
from app.infra.external.open_meteo_client import get_forecast

router = APIRouter(
    prefix="/weather",
    tags = ["Weather"]
)

@router.get("/forecast")
async def weather():
    return await get_forecast()