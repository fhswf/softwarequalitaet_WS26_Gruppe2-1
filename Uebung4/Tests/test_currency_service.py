# Implementiert von: BNWK, NSBG

"""
Tests für den Currency-API Service (Team B)
===========================================

Die Currency-API wird in allen Tests mit unittest.mock.patch gemockt,
es finden keine echten HTTP-Aufrufe statt.

Wechselkurs-Bewertungen (Beispiel: EUR → USD):
- < 0.90:     "sehr ungünstig"
- 0.90-0.99:  "ungünstig"
- 1.00-1.09:  "fair"
- 1.10-1.19:  "günstig"
- ≥ 1.20:     "sehr günstig"

TDD-Prozess: RED → GREEN → REFACTOR → wiederholen!
"""

from unittest.mock import Mock, patch

import pytest
import requests

from ..Code.currency_service import get_exchange_rate_assessment


@pytest.fixture
def mock_get():
    """Ersetzt requests.get für die Dauer eines Tests durch einen Mock."""
    with patch("requests.get") as mock:
        yield mock


def api_liefert_kurs(mock_get, kurs):
    """Lässt die gemockte Currency-API den angegebenen Wechselkurs liefern."""
    mock_get.return_value.json.return_value = {"rate": kurs}


def api_mit_waehrungspaaren(kurse):
    """
    Liefert eine side_effect-Funktion für requests.get, die je nach
    Währungspaar in der URL einen eigenen Kurs zurückgibt.

    Anders als im README-Beispiel wird nicht json ersetzt (json() wird ohne
    die URL aufgerufen und hätte einen TypeError ausgelöst), sondern
    requests.get selbst.
    """

    def fake_get(url, **kwargs):
        query = url.split("?")[1]
        params = dict(teil.split("=") for teil in query.split("&"))
        response = Mock()
        response.json.return_value = {"rate": kurse[(params["from"], params["to"])]}
        return response

    return fake_get


class TestCurrencyService:
    """Tests für den Currency-API Service, in der Reihenfolge der TDD-Zyklen."""

    # TDD-Zyklus 1: RED von BNWK
    # TDD-Zyklus 1: GREEN von NSBG
    def test_fair(self, mock_get):
        api_liefert_kurs(mock_get, 1.05)

        result = get_exchange_rate_assessment("EUR", "USD")

        assert result == "fair"
        mock_get.assert_called_once_with(
            "https://api.exchangerate.com/convert?from=EUR&to=USD", timeout=5
        )

    # TDD-Zyklus 2: RED von NSBG
    # TDD-Zyklus 2: GREEN von BNWK
    def test_sehr_unguenstig(self, mock_get):
        api_liefert_kurs(mock_get, 0.85)
        assert get_exchange_rate_assessment("EUR", "USD") == "sehr ungünstig"

    # TDD-Zyklus 3: RED von BNWK
    # TDD-Zyklus 3: GREEN von NSBG
    def test_unguenstig(self, mock_get):
        api_liefert_kurs(mock_get, 0.95)
        assert get_exchange_rate_assessment("EUR", "USD") == "ungünstig"

    # TDD-Zyklus 4: RED von NSBG
    # TDD-Zyklus 4: GREEN von BNWK
    def test_guenstig(self, mock_get):
        api_liefert_kurs(mock_get, 1.15)
        assert get_exchange_rate_assessment("EUR", "USD") == "günstig"

    # TDD-Zyklus 5: RED von BNWK
    # TDD-Zyklus 5: GREEN von NSBG
    # TDD-Zyklus 5: REFACTOR von BNWK & NSBG
    def test_sehr_guenstig(self, mock_get):
        api_liefert_kurs(mock_get, 1.25)
        assert get_exchange_rate_assessment("EUR", "USD") == "sehr günstig"

    # TDD-Zyklus 6: Absicherungstest von NSBG (sofort GREEN, kein neuer Code nötig)
    @pytest.mark.parametrize(
        "kurs, erwartet",
        [
            (0.89, "sehr ungünstig"),
            (0.90, "ungünstig"),
            (0.99, "ungünstig"),
            (0.995, "ungünstig"),
            (1.00, "fair"),
            (1.09, "fair"),
            (1.10, "günstig"),
            (1.19, "günstig"),
            (1.20, "sehr günstig"),
        ],
    )
    def test_grenzwerte(self, mock_get, kurs, erwartet):
        api_liefert_kurs(mock_get, kurs)
        assert get_exchange_rate_assessment("EUR", "USD") == erwartet

    # TDD-Zyklus 7: RED von BNWK
    # TDD-Zyklus 7: GREEN von NSBG
    def test_http_fehler_wird_weitergereicht(self, mock_get):
        api_liefert_kurs(mock_get, 1.05)
        mock_get.return_value.raise_for_status.side_effect = requests.HTTPError(
            "503 Service Unavailable"
        )

        with pytest.raises(requests.HTTPError):
            get_exchange_rate_assessment("EUR", "USD")

    # TDD-Zyklus 8: Absicherungstest von NSBG (sofort GREEN, kein neuer Code nötig)
    def test_verschiedene_waehrungspaare(self, mock_get):
        # Laut Tabelle ist 0.85 "sehr ungünstig". Der Kommentar im
        # README-Beispiel ("ungünstig") widerspricht der Tabelle.
        mock_get.side_effect = api_mit_waehrungspaaren(
            {("EUR", "USD"): 1.05, ("EUR", "GBP"): 0.85, ("USD", "EUR"): 1.15}
        )

        assert get_exchange_rate_assessment("EUR", "USD") == "fair"
        assert get_exchange_rate_assessment("EUR", "GBP") == "sehr ungünstig"
        assert get_exchange_rate_assessment("USD", "EUR") == "günstig"
        assert mock_get.call_count == 3
