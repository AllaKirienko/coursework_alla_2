from src.models.aeroplane import Aeroplane
from src.services.sorters import get_top_n, sort_by_altitude


def test_sort_by_altitude() -> None:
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
        "Italy",
        220,
        10000,
    )

    result = sort_by_altitude(
        [plane1, plane2, plane3]
    )

    assert result == [plane2, plane3, plane1]


def test_get_top_n() -> None:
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
        "Italy",
        220,
        10000,
    )

    result = get_top_n(
        [plane1, plane2, plane3],
        2,
    )

    assert result == [plane2, plane3]
