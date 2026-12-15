# Implementiert von: CSKK, VRGA

"""
Implementierung: Weather-API Service
====================================

Die Funktion get_weather_category():
1. ruft die Weather-API auf (in den Tests gemockt),
2. extrahiert die Temperatur,
3. gibt die passende Kategorie zurück.

API-URL: https://api.weather.com/current?city={city}
Response-Format: {"temperature": 20}
"""

import requests

WEATHER_API_URL = "https://api.weather.com/current?city={city}"
REQUEST_TIMEOUT_SECONDS = 5


def get_weather_category(city: str) -> str:
    """
    Ruft Weather-API auf und gibt Temperatur-Kategorie zurück

    Args:
        city: Stadt, für die das Wetter abgefragt wird

    Returns:
        Temperatur-Kategorie als String:
        - "frostgefahr" (< 0°C)
        - "kalt" (0-10°C)
        - "kühl" (11-15°C)
        - "angenehm" (16-24°C)
        - "warm" (25-30°C)
        - "heiß" (> 30°C)
    """
    temperature = _fetch_temperature(city)
    return categorize_temperature(temperature)


def _fetch_temperature(city: str) -> float:
    """Fragt die aktuelle Temperatur einer Stadt bei der Weather-API ab."""
    response = requests.get(
        WEATHER_API_URL.format(city=city), timeout=REQUEST_TIMEOUT_SECONDS
    )
    response.raise_for_status()
    return response.json()["temperature"]


def categorize_temperature(temperature: float) -> str:
    """
    Ordnet eine Temperatur in °C einer Kategorie zu.

    Die Bereiche der Aufgabe sind ganzzahlig angegeben. Werte zwischen zwei
    Bereichen (z. B. 10.5) zählen zum höheren Bereich, passend zu
    "> 30°C → heiß".
    """
    if temperature < 0:
        return "frostgefahr"
    if temperature <= 10:
        return "kalt"
    if temperature <= 15:
        return "kühl"
    if temperature <= 24:
        return "angenehm"
    if temperature <= 30:
        return "warm"
    return "heiß"
