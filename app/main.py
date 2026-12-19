from fastapi import FastAPI
from app.controller.forecast_controller import router as weather_router

app = FastAPI(
    title = "OpenWeather Integration",
    description = "OpenWeather API integration using FastAPI",
    version = "1.0.0",
    docs_url="/swagger",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

app.include_router(weather_router)

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

