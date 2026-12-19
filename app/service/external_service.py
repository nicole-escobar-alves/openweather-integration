from app.infra.external.open_meteo_client import get_city_or_postal_code
from app.domain.model.geocoding import Geocoding

class ExternalService:

    @staticmethod
    async def get_geocoding(geo:Geocoding):
        
        
        result = await get_city_or_postal_code(geo)

        return result
    

