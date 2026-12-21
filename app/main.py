from contextlib import asynccontextmanager

from app.api.controller.forecast_controller import router as weather_router
from app.api.controller.geocoding_controller import router as geocoding_router

from fastapi import FastAPI

from app.infra.database.base import Base
from app.infra.database.connections import engine

# Importar as entidades para registrá-las no metadata
from app.infra.database.entity.geocoding_entity import GeocodingEntity
from app.infra.database.entity.forecast_entity import WeatherForecastEntity

@asynccontextmanager
async def lifespan(app: FastAPI):

    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

    yield

    await engine.dispose()
    
app = FastAPI(
    title = "OpenWeather Integration",
    description = "OpenWeather API integration using FastAPI",
    version = "1.0.0",
    docs_url="/swagger",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan
)

app.include_router(weather_router)
app.include_router(geocoding_router)

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

