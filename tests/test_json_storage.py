import json

from src.models.aeroplane import Aeroplane
from src.storage.json_storage import JSONSaver


def create_plane() -> Aeroplane:
    return Aeroplane(
        "ABC123",
        "TEST123",
        "France",
        250,
        10000,
    )


def test_json_saver_creates_file(tmp_path) -> None:
    filename = tmp_path / "aeroplanes.json"

    JSONSaver(str(filename))

    assert filename.exists()

    with filename.open(encoding="utf-8") as file:
        assert json.load(file) == []


def test_add_aeroplane(tmp_path) -> None:
    filename = tmp_path / "aeroplanes.json"

    saver = JSONSaver(str(filename))
    plane = create_plane()

    saver.add_aeroplane(plane)

    result = saver.get_aeroplanes()

    assert len(result) == 1
    assert result[0]["icao24"] == "ABC123"
    assert result[0]["callsign"] == "TEST123"
    assert result[0]["country"] == "France"
    assert result[0]["velocity"] == 250.0
    assert result[0]["altitude"] == 10000.0


def test_get_aeroplanes(tmp_path) -> None:
    filename = tmp_path / "aeroplanes.json"

    saver = JSONSaver(str(filename))
    plane = create_plane()

    saver.add_aeroplane(plane)

    result = saver.get_aeroplanes()

    assert len(result) == 1
    assert result[0]["icao24"] == "ABC123"


def test_delete_aeroplane(tmp_path) -> None:
    filename = tmp_path / "aeroplanes.json"

    saver = JSONSaver(str(filename))
    plane = create_plane()

    saver.add_aeroplane(plane)
    saver.delete_aeroplane(plane)

    assert saver.get_aeroplanes() == []


def test_get_aeroplanes_invalid_json(tmp_path) -> None:
    filename = tmp_path / "aeroplanes.json"

    filename.write_text(
        "invalid json",
        encoding="utf-8",
    )

    saver = JSONSaver(str(filename))

    assert saver.get_aeroplanes() == []
