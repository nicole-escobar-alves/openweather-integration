from fastapi import APIRouter
from app.infra.external.open_meteo_client import get_forecast

router = APIRouter(
    prefix="/weather",
    tags = ["Weather"]
)

@router.get("/")
async def weather():
    return await get_forecast()