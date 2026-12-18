from fastapi import FastAPI

from app.infra.external.OpenMeteoClient import get_weather

app = FastAPI(
    title = "OpenWeather Integration",
    description = "OpenWeather API integration using FastAPI",
    version = "1.0.0"
)

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.get("/weather")
async def weather():
    return await get_weather()