from app.domain.model.geocoding import Location
from app.infra.external.model.geocoding_response import OpenMeteoGeocodingResponse
from app.infra.database.entity.geocoding_entity import GeocodingEntity


class GeocodingMapper:

    @staticmethod
    def from_external(
        geo: OpenMeteoGeocodingResponse
    ) -> Location:

        return Location(
            external_id=geo.id,
            name=geo.name,
            latitude=geo.latitude,
            longitude=geo.longitude,
            elevation=geo.elevation,
            country_id=geo.country_id,
            country=geo.country
        )

    @staticmethod
    def to_entity(geo: Location) -> GeocodingEntity:

        return GeocodingEntity(
            external_id=geo.external_id,
            name=geo.name,
            latitude=geo.latitude,
            longitude=geo.longitude,
            elevation=geo.elevation,
            country_id=geo.country_id,
            country=geo.country
        )
    
    @staticmethod
    def to_entity_list(
        locations: list[Location]
    ) -> list[GeocodingEntity]:

        return [
            GeocodingMapper.to_entity(location)
            for location in locations
        ]

    @staticmethod
    def from_entity(geo: GeocodingEntity) -> Location:

        return Location(
            external_id=geo.external_id,
            name=geo.name,
            latitude=geo.latitude,
            longitude=geo.longitude,
            elevation=geo.elevation,
            country_id=geo.country_id,
            country=geo.country
        )
        
    @staticmethod
    def from_entity_list(
        entities: list[GeocodingEntity]
    ) -> list[Location]:

        return [
            GeocodingMapper.to_entity(entity)
            for entity in entities
        ]