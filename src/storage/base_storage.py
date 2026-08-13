from abc import ABC, abstractmethod


class BaseStorage(ABC):
    """Абстрактный класс для хранения данных."""

    @abstractmethod
    def add_aeroplane(self, aeroplane):
        """Добавление самолёта."""
        pass

    @abstractmethod
    def get_aeroplanes(self):
        """Получение самолётов."""
        pass

    @abstractmethod
    def delete_aeroplane(self, aeroplane):
        """Удаление самолёта."""
        pass
