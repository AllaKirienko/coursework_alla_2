from src.models.aeroplane import Aeroplane
from src.services.filters import filter_by_country


def test_filter_by_country() -> None:
    plane1 = Aeroplane(
        "AAA111",
        "PLANE1",
        "France",
        200,
        8000,
    )

    plane2 = Aeroplane(
        "BBB222",
        "PLANE2",
        "Spain",
        250,
        12000,
    )

    plane3 = Aeroplane(
        "CCC333",
        "PLANE3",
        "France",
        220,
        10000,
    )

    result = filter_by_country(
        [plane1, plane2, plane3],
        "France",
    )

    assert result == [plane1, plane3]


def test_filter_by_country_is_case_insensitive() -> None:
    plane = Aeroplane(
        "AAA111",
        "PLANE1",
        "France",
        200,
        8000,
    )

    result = filter_by_country(
        [plane],
        "france",
    )

    assert result == [plane]


def test_filter_by_country_returns_empty_list() -> None:
    plane = Aeroplane(
        "AAA111",
        "PLANE1",
        "France",
        200,
        8000,
    )

    result = filter_by_country(
        [plane],
        "Germany",
    )

    assert result == []
