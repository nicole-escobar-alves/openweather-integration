from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from sqlalchemy.dialects.postgresql import insert

from app.domain.mapper.geocoding_mapper import GeocodingMapper
from app.domain.model.geocoding import Location
from app.infra.database.entity.geocoding_entity import GeocodingEntity


class GeocodingRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_geocoding_id(
        self,
        geocoding_id: int
    ) -> Location | None:

        query = select(GeocodingEntity).where(
            GeocodingEntity.external_id == geocoding_id
        )

        result = await self.db.execute(query)
        
        entity = result.scalar_one_or_none()

        if entity is None:
            return None

        return GeocodingMapper.from_entity(entity)


    async def save_or_update(
        self,
        locations: list[Location]
    ) -> list[Location]:

        if not locations:
            return []

        entities = GeocodingMapper.to_entity_list(locations)

        values = GeocodingMapper.to_insert_values(entities)

        statement = insert(GeocodingEntity).values(values)

        statement = statement.on_conflict_do_update(
            index_elements=["external_id"],
            set_={
                "name": statement.excluded.name,
                "latitude": statement.excluded.latitude,
                "longitude": statement.excluded.longitude,
                "elevation": statement.excluded.elevation,
                "country_id": statement.excluded.country_id,
                "country": statement.excluded.country,
            }
        ).returning(GeocodingEntity)

        result = await self.db.execute(statement)

        saved_entities = result.scalars().all()

        return GeocodingMapper.from_entity_list(saved_entities)