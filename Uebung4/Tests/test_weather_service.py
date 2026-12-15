# Implementiert von: CSKK, VRGA

"""
Tests für den Weather-API Service (Team A)
==========================================

Die Weather-API wird in allen Tests mit unittest.mock.patch gemockt,
es finden keine echten HTTP-Aufrufe statt.

Temperatur-Kategorien:
- < 0°C:      "frostgefahr"
- 0-10°C:     "kalt"
- 11-15°C:    "kühl"
- 16-24°C:    "angenehm"
- 25-30°C:    "warm"
- > 30°C:     "heiß"

TDD-Prozess: RED → GREEN → REFACTOR → wiederholen!
"""

from unittest.mock import Mock, patch

import pytest
import requests

from ..Code.weather_service import get_weather_category


@pytest.fixture
def mock_get():
    """Ersetzt requests.get für die Dauer eines Tests durch einen Mock."""
    with patch("requests.get") as mock:
        yield mock


def api_liefert_temperatur(mock_get, temperatur):
    """Lässt die gemockte Weather-API die angegebene Temperatur liefern."""
    mock_get.return_value.json.return_value = {"temperature": temperatur}


def api_mit_staedten(temperaturen):
    """
    Liefert eine side_effect-Funktion für requests.get, die je nach Stadt
    in der URL eine eigene Antwort zurückgibt.

    Anders als im README-Beispiel wird nicht json ersetzt (json() wird ohne
    die URL aufgerufen und hätte einen TypeError ausgelöst), sondern
    requests.get selbst.
    """

    def fake_get(url, **kwargs):
        stadt = url.split("city=")[1]
        response = Mock()
        response.json.return_value = {"temperature": temperaturen[stadt]}
        return response

    return fake_get


class TestWeatherService:
    """Tests für den Weather-API Service, in der Reihenfolge der TDD-Zyklen."""

    # TDD-Zyklus 1: RED von CSKK
    # TDD-Zyklus 1: GREEN von VRGA
    def test_angenehm(self, mock_get):
        api_liefert_temperatur(mock_get, 20)

        result = get_weather_category("Berlin")

        assert result == "angenehm"
        mock_get.assert_called_once_with(
            "https://api.weather.com/current?city=Berlin", timeout=5
        )

    # TDD-Zyklus 2: RED von VRGA
    # TDD-Zyklus 2: GREEN von CSKK
    def test_frostgefahr(self, mock_get):
        api_liefert_temperatur(mock_get, -5)
        assert get_weather_category("Berlin") == "frostgefahr"

    # TDD-Zyklus 3: RED von CSKK
    # TDD-Zyklus 3: GREEN von VRGA
    def test_kalt(self, mock_get):
        api_liefert_temperatur(mock_get, 5)
        assert get_weather_category("Berlin") == "kalt"

    # TDD-Zyklus 4: RED von VRGA
    # TDD-Zyklus 4: GREEN von CSKK
    def test_kuehl(self, mock_get):
        api_liefert_temperatur(mock_get, 13)
        assert get_weather_category("Berlin") == "kühl"

    # TDD-Zyklus 5: RED von CSKK
    # TDD-Zyklus 5: GREEN von VRGA
    def test_warm(self, mock_get):
        api_liefert_temperatur(mock_get, 28)
        assert get_weather_category("Berlin") == "warm"

    # TDD-Zyklus 6: RED von VRGA
    # TDD-Zyklus 6: GREEN von CSKK
    # TDD-Zyklus 6: REFACTOR von CSKK & VRGA
    def test_heiss(self, mock_get):
        api_liefert_temperatur(mock_get, 35)
        assert get_weather_category("Berlin") == "heiß"

    # TDD-Zyklus 7: Absicherungstest von CSKK (sofort GREEN, kein neuer Code nötig)
    @pytest.mark.parametrize(
        "temperatur, erwartet",
        [
            (-1, "frostgefahr"),
            (0, "kalt"),
            (10, "kalt"),
            (10.5, "kühl"),
            (11, "kühl"),
            (15, "kühl"),
            (16, "angenehm"),
            (24, "angenehm"),
            (25, "warm"),
            (30, "warm"),
            (30.5, "heiß"),
            (31, "heiß"),
        ],
    )
    def test_grenzwerte(self, mock_get, temperatur, erwartet):
        api_liefert_temperatur(mock_get, temperatur)
        assert get_weather_category("Berlin") == erwartet

    # TDD-Zyklus 8: RED von VRGA
    # TDD-Zyklus 8: GREEN von CSKK
    def test_http_fehler_wird_weitergereicht(self, mock_get):
        api_liefert_temperatur(mock_get, 20)
        mock_get.return_value.raise_for_status.side_effect = requests.HTTPError(
            "503 Service Unavailable"
        )

        with pytest.raises(requests.HTTPError):
            get_weather_category("Berlin")

    # TDD-Zyklus 9: Absicherungstest von VRGA (sofort GREEN, kein neuer Code nötig)
    def test_verschiedene_staedte(self, mock_get):
        mock_get.side_effect = api_mit_staedten(
            {"Berlin": 20, "München": -5, "Hamburg": 25}
        )

        assert get_weather_category("Berlin") == "angenehm"
        assert get_weather_category("München") == "frostgefahr"
        assert get_weather_category("Hamburg") == "warm"
        assert mock_get.call_count == 3
