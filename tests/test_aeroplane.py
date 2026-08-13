import pytest

from src.models.aeroplane import Aeroplane


def test_create_aeroplane() -> None:
    plane = Aeroplane(
        "ABC123",
        " TEST123 ",
        "France",
        250.5,
        10000,
    )

    assert plane.icao24 == "ABC123"
    assert plane.callsign == "TEST123"
    assert plane.country == "France"
    assert plane.velocity == 250.5
    assert plane.altitude == 10000.0


def test_none_values() -> None:
    plane = Aeroplane(
        "ABC123",
        "TEST123",
        "France",
        None,
        None,
    )

    assert plane.velocity == 0.0
    assert plane.altitude == 0.0


def test_negative_value_raises_error() -> None:
    with pytest.raises(ValueError):
        Aeroplane(
            "ABC123",
            "TEST123",
            "France",
            -100,
            10000,
        )


def test_less_than() -> None:
    plane1 = Aeroplane(
        "ABC123",
        "TEST123",
        "France",
        200,
        10000,
    )

    plane2 = Aeroplane(
        "DEF456",
        "TEST456",
        "Spain",
        300,
        9000,
    )

    assert plane1 < plane2


def test_greater_than() -> None:
    plane1 = Aeroplane(
        "ABC123",
        "TEST123",
        "France",
        300,
        10000,
    )

    plane2 = Aeroplane(
        "DEF456",
        "TEST456",
        "Spain",
        200,
        9000,
    )

    assert plane1 > plane2


def test_higher_than() -> None:
    plane1 = Aeroplane(
        "ABC123",
        "TEST123",
        "France",
        200,
        12000,
    )

    plane2 = Aeroplane(
        "DEF456",
        "TEST456",
        "Spain",
        300,
        9000,
    )

    assert plane1.higher_than(plane2)


def test_from_opensky() -> None:
    raw_plane = [
        "39de4e",
        "TVF6410 ",
        "France",
        1785393196,
        1785393196,
        4.2048,
        43.3072,
        11887.2,
        False,
        237.66,
        153.38,
        0,
        None,
        12611.1,
        "7657",
        False,
        0,
    ]

    plane = Aeroplane.from_opensky(raw_plane)

    assert plane.icao24 == "39de4e"
    assert plane.callsign == "TVF6410"
    assert plane.country == "France"
    assert plane.velocity == 237.66
    assert plane.altitude == 11887.2


def test_cast_to_object_list() -> None:
    raw_planes = [
        [
            "ABC123",
            "TEST123 ",
            "France",
            0,
            0,
            0,
            0,
            10000,
            False,
            250,
        ],
        [
            "DEF456",
            "TEST456 ",
            "Spain",
            0,
            0,
            0,
            0,
            9000,
            False,
            200,
        ],
    ]

    planes = Aeroplane.cast_to_object_list(raw_planes)

    assert len(planes) == 2
    assert planes[0].callsign == "TEST123"
    assert planes[1].altitude == 9000.0


def test_cast_to_object_list_skips_invalid_data() -> None:
    raw_planes = [
        ["ABC123"],
        [
            "DEF456",
            "TEST456",
            "Spain",
            0,
            0,
            0,
            0,
            9000,
            False,
            200,
        ],
    ]

    planes = Aeroplane.cast_to_object_list(raw_planes)

    assert len(planes) == 1
    assert planes[0].icao24 == "DEF456"


def test_cast_to_object_list_skips_invalid_value() -> None:
    raw_planes = [
        [
            "ABC123",
            "TEST123",
            "France",
            0,
            0,
            0,
            0,
            -100,
            False,
            250,
        ],
        [
            "DEF456",
            "TEST456",
            "Spain",
            0,
            0,
            0,
            0,
            9000,
            False,
            200,
        ],
    ]

    planes = Aeroplane.cast_to_object_list(raw_planes)

    assert len(planes) == 1
    assert planes[0].icao24 == "DEF456"
