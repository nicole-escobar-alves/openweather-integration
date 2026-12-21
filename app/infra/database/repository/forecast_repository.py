from sqlalchemy.ext.asyncio import AsyncSession

from app.infra.database.entity import WeatherForecast


class WeatherForecastRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_weather_forecast(
        self,
        forecasts_data: list[dict]
    ) -> list[WeatherForecast]:

        forecasts = [
            WeatherForecast(**forecast)
            for forecast in forecasts_data
        ]

        self.db.add_all(forecasts)

        await self.db.flush()

        return forecasts