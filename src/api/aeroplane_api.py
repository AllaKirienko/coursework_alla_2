import requests

from src.api.base_api import BaseAPI


class AeroplanesAPI(BaseAPI):
    """Класс для работы с API самолётов."""

    def __init__(self) -> None:
        self.session = requests.Session()

    def get_country_coordinates(self, country: str) -> dict:
        """Получение координат страны."""

        url = "https://nominatim.openstreetmap.org/search"

        params = {
            "q": country,
            "format": "json",
            "limit": 1,
        }

        headers = {
            "User-Agent": "coursework-alla-2"
        }

        try:
            response = self.session.get(
                url,
                params=params,
                headers=headers,
                timeout=10
            )
            response.raise_for_status()
        except requests.RequestException as error:
            raise ConnectionError(
                "Ошибка при подключении к Nominatim API"
            ) from error

        data = response.json()

        if not data:
            raise ValueError(
                f"Страна {country} не найдена"
            )

        return {
            "boundingbox": data[0]["boundingbox"],
            "name": data[0]["display_name"]
        }

    def get_aeroplanes(self, country: str) -> dict:
        """Получение информации о самолётах."""

        coordinates = self.get_country_coordinates(country)

        boundingbox = coordinates["boundingbox"]

        south = boundingbox[0]
        north = boundingbox[1]
        west = boundingbox[2]
        east = boundingbox[3]

        url = "https://opensky-network.org/api/states/all"

        params = {
            "lamin": south,
            "lamax": north,
            "lomin": west,
            "lomax": east,
        }

        try:
            response = self.session.get(
                url,
                params=params,
                timeout=10
            )
            response.raise_for_status()
        except requests.RequestException as error:
            raise ConnectionError(
                "Ошибка при подключении к OpenSky API"
            ) from error

        data = response.json()

        return data
