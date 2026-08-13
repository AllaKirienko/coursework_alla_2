class Aeroplane:
    """Класс для хранения информации о самолёте."""

    def __init__(
        self,
        icao24: str,
        callsign: str,
        country: str,
        velocity: float,
        altitude: float,
    ) -> None:

        self.icao24: str = icao24
        self.callsign: str = callsign.strip()
        self.country: str = country
        self.velocity: float = self._validate_number(velocity)
        self.altitude: float = self._validate_number(altitude)

    @staticmethod
    def _validate_number(value: float) -> float:
        """Проверка числовых значений."""

        if value is None:
            return 0.0

        value = float(value)

        if value < 0:
            raise ValueError(
                "Значение не может быть отрицательным"
            )

        return value

    def __lt__(self, other: "Aeroplane") -> bool:
        """Сравнение самолётов по скорости."""
        return self.velocity < other.velocity

    def __gt__(self, other: "Aeroplane") -> bool:
        """Сравнение самолётов по скорости."""
        return self.velocity > other.velocity

    def higher_than(self, other: "Aeroplane") -> bool:
        """Проверка, выше ли самолёт."""
        return self.altitude > other.altitude

    @classmethod
    def from_opensky(cls, data: list) -> "Aeroplane":
        """Создание объекта самолёта из ответа OpenSky."""

        return cls(
            icao24=data[0],
            callsign=data[1] or "Unknown",
            country=data[2] or "Unknown",
            velocity=data[9] or 0,
            altitude=data[7] or 0,
        )

    @classmethod
    def cast_to_object_list(cls, data: list) -> list["Aeroplane"]:
        """Преобразование списка самолётов OpenSky в объекты."""

        aeroplanes = []

        for item in data:
            try:
                aeroplanes.append(
                    cls.from_opensky(item)
                )
            except (IndexError, TypeError, ValueError):
                continue

        return aeroplanes
