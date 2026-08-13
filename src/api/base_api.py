from abc import ABC, abstractmethod


class BaseAPI(ABC):
    """Абстрактный класс для работы с API."""

    @abstractmethod
    def get_country_coordinates(self, country: str) -> dict:
        """Получение координат страны."""
        pass

    @abstractmethod
    def get_aeroplanes(self, country: str) -> list:
        """Получение информации о самолётах."""
        pass
