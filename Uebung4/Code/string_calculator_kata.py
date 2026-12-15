# Implementiert von: BNWK, NSBG

"""
TDD Kata: String Calculator

Regeln:
- "" -> 0
- "1" -> 1
- "1,2" -> 3, beliebig viele Zahlen werden summiert
- "1\n2,3" -> 6 (Newline als zusätzliches Trennzeichen)

Erweiterungen:
- Negative Zahlen werfen einen ValueError mit der Liste der negativen Werte
- Zahlen > 1000 werden ignoriert
"""

DELIMITER = ","
NEWLINE = "\n"
MAX_VALUE = 1000


def add(numbers: str) -> int:
    """
    Summiert die Zahlen eines Strings.

    Args:
        numbers: Zahlen, getrennt durch Komma oder Zeilenumbruch

    Returns:
        Summe der Zahlen bis einschließlich MAX_VALUE, 0 für einen leeren String

    Raises:
        ValueError: wenn negative Zahlen enthalten sind (mit Liste der Werte)
    """
    values = _parse_numbers(numbers)
    _reject_negatives(values)
    return sum(zahl for zahl in values if zahl <= MAX_VALUE)


def _parse_numbers(numbers: str) -> list[int]:
    """Zerlegt den Eingabe-String in eine Liste von Ganzzahlen."""
    if not numbers:
        return []
    return [int(zahl) for zahl in numbers.replace(NEWLINE, DELIMITER).split(DELIMITER)]


def _reject_negatives(values: list[int]) -> None:
    """Wirft einen ValueError, der alle negativen Werte auflistet."""
    negatives = [zahl for zahl in values if zahl < 0]
    if negatives:
        raise ValueError(f"Negative Zahlen nicht erlaubt: {negatives}")
