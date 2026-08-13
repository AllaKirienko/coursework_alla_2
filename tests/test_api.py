from unittest.mock import Mock

import pytest

from src.api.aeroplane_api import AeroplanesAPI


def test_get_country_coordinates() -> None:
    api = AeroplanesAPI()

    response = Mock()
    response.json.return_value = [
        {
            "boundingbox": [
                "27.4335426",
                "43.9933088",
                "-18.3936845",
                "4.5918885",
            ],
            "display_name": "España",
        }
    ]

    api.session.get = Mock(return_value=response)

    result = api.get_country_coordinates("Spain")

    assert result["boundingbox"] == [
        "27.4335426",
        "43.9933088",
        "-18.3936845",
        "4.5918885",
    ]
    assert result["name"] == "España"


def test_country_not_found() -> None:
    api = AeroplanesAPI()

    response = Mock()
    response.json.return_value = []

    api.session.get = Mock(return_value=response)

    with pytest.raises(ValueError):
        api.get_country_coordinates("UnknownCountry")


def test_get_aeroplanes() -> None:
    api = AeroplanesAPI()

    api.get_country_coordinates = Mock(
        return_value={
            "boundingbox": [
                "40",
                "41",
                "2",
                "3",
            ]
        }
    )

    response = Mock()
    response.json.return_value = {
        "time": 123456,
        "states": [
            [
                "abc123",
                "TEST123",
                "France",
                0,
                0,
                2.5,
                40.5,
                10000,
                False,
                250,
            ]
        ],
    }

    api.session.get = Mock(return_value=response)

    result = api.get_aeroplanes("France")

    assert "states" in result
    assert len(result["states"]) == 1
    assert result["states"][0][0] == "abc123"


def test_nominatim_connection_error() -> None:
    import requests

    api = AeroplanesAPI()

    api.session.get = Mock(
        side_effect=requests.RequestException
    )

    with pytest.raises(ConnectionError):
        api.get_country_coordinates("France")


def test_opensky_connection_error() -> None:
    import requests

    api = AeroplanesAPI()

    api.get_country_coordinates = Mock(
        return_value={
            "boundingbox": [
                "40",
                "41",
                "2",
                "3",
            ]
        }
    )

    api.session.get = Mock(
        side_effect=requests.RequestException
    )

    with pytest.raises(ConnectionError):
        api.get_aeroplanes("France")
