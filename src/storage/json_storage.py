import json
from pathlib import Path

from src.storage.base_storage import BaseStorage


class JSONSaver(BaseStorage):
    """Класс для сохранения самолётов в JSON."""

    def __init__(self, filename: str = "data/aeroplanes.json") -> None:
        self.filename = Path(filename)

        if not self.filename.exists():
            self.filename.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            self.filename.write_text(
                "[]",
                encoding="utf-8"
            )

    def add_aeroplane(self, aeroplane) -> None:
        """Добавление самолёта в JSON."""

        aeroplanes = self.get_aeroplanes()

        aeroplanes.append(
            {
                "icao24": aeroplane.icao24,
                "callsign": aeroplane.callsign,
                "country": aeroplane.country,
                "velocity": aeroplane.velocity,
                "altitude": aeroplane.altitude,
            }
        )

        self.filename.write_text(
            json.dumps(
                aeroplanes,
                indent=4,
                ensure_ascii=False
            ),
            encoding="utf-8"
        )

    def get_aeroplanes(self) -> list:
        """Получение самолётов из JSON."""

        try:
            with self.filename.open(
                    encoding="utf-8"
            ) as file:
                return json.load(file)

        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def delete_aeroplane(self, aeroplane) -> None:
        """Удаление самолёта из JSON."""

        aeroplanes = self.get_aeroplanes()

        aeroplanes = [
            item
            for item in aeroplanes
            if item["icao24"] != aeroplane.icao24
        ]

        self.filename.write_text(
            json.dumps(
                aeroplanes,
                indent=4,
                ensure_ascii=False
            ),
            encoding="utf-8"
        )
