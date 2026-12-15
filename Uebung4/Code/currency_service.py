# Implementiert von: BNWK, NSBG

"""
Implementierung: Currency-API Service
=====================================

Die Funktion get_exchange_rate_assessment():
1. ruft die Currency-API auf (in den Tests gemockt),
2. extrahiert den Wechselkurs,
3. gibt die passende Bewertung zurück.

API-URL: https://api.exchangerate.com/convert?from={from_currency}&to={to_currency}
Response-Format: {"rate": 1.05}
"""

import requests

CURRENCY_API_URL = (
    "https://api.exchangerate.com/convert?from={from_currency}&to={to_currency}"
)
REQUEST_TIMEOUT_SECONDS = 5


def get_exchange_rate_assessment(from_currency: str, to_currency: str) -> str:
    """
    Ruft Currency-API auf und gibt Bewertung des Wechselkurses zurück

    Args:
        from_currency: Ausgangswährung (z.B. "EUR")
        to_currency: Zielwährung (z.B. "USD")

    Returns:
        Bewertung als String:
        - "sehr ungünstig" (< 0.90)
        - "ungünstig" (0.90-0.99)
        - "fair" (1.00-1.09)
        - "günstig" (1.10-1.19)
        - "sehr günstig" (≥ 1.20)
    """
    rate = _fetch_rate(from_currency, to_currency)
    return assess_exchange_rate(rate)


def _fetch_rate(from_currency: str, to_currency: str) -> float:
    """Fragt den aktuellen Wechselkurs bei der Currency-API ab."""
    response = requests.get(
        CURRENCY_API_URL.format(from_currency=from_currency, to_currency=to_currency),
        timeout=REQUEST_TIMEOUT_SECONDS,
    )
    response.raise_for_status()
    return response.json()["rate"]


def assess_exchange_rate(rate: float) -> str:
    """
    Bewertet einen Wechselkurs.

    Jeder Bereich gilt bis ausschließlich zur nächsten Grenze. Werte zwischen
    den Bereichen der Aufgabe (z. B. 0.995) zählen damit zum niedrigeren
    Bereich, passend zu "≥ 1.20 → sehr günstig".
    """
    if rate < 0.90:
        return "sehr ungünstig"
    if rate < 1.00:
        return "ungünstig"
    if rate < 1.10:
        return "fair"
    if rate < 1.20:
        return "günstig"
    return "sehr günstig"
