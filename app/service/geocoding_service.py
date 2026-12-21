from app.domain.mapper.geocoding_mapper import GeocodingMapper
from app.domain.model.geocoding import Location
from app.api.schemas.geocoding_request import GeocodingRequest
from app.infra.database.repository.geocoding_repository import GeocodingRepository
from app.infra.external.open_meteo_client import get_city_or_postal_code


class GeocodingService:

    def __init__(self, repository: GeocodingRepository):
        self.repository = repository

    async def get_geocoding(
        self,
        geo: GeocodingRequest
    ) -> list[Location]:

        external_results = await get_city_or_postal_code(geo)

        locations = [
            GeocodingMapper.from_external(result)
            for result in external_results
        ]

        return await self.repository.create(locations)