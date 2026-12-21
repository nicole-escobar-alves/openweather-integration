from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.mapper.geocoding_mapper import GeocodingMapper
from app.domain.model.geocoding import Location
from app.infra.database.entity.geocoding_entity import GeocodingEntity


class GeocodingRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_geocoding_id(
        self,
        geocoding_id: int
    ) -> GeocodingEntity | None:

        query = select(GeocodingEntity).where(
            GeocodingEntity.external_id == geocoding_id
        )

        result = await self.db.execute(query)

        return result.scalar_one_or_none()


    async def create(self, locations: list[Location]) -> list[Location]:

        if not locations: 
            return []
        
        entities = GeocodingMapper.to_entity_list(locations)

        self.db.add_all(entities)

        await self.db.flush()

        return GeocodingMapper.from_entity_list(entities)