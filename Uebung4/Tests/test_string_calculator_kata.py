# Implementiert von: BNWK, NSBG

"""
Tests für die String-Calculator-Kata (Team B)
=============================================

String Calculator-Regeln:
- Leerer String → 0
- Ein String mit einer Zahl → diese Zahl
- Zwei Zahlen mit Komma getrennt → Summe
- Beliebig viele Zahlen → Summe aller
- Neue Zeilen als Trenner erlaubt: "1\n2,3" → 6
- Erweiterung: Negative Zahlen werfen ValueError mit Liste der negativen Werte
- Erweiterung: Zahlen > 1000 werden ignoriert

TDD-Prozess: RED → GREEN → REFACTOR → wiederholen!
"""

import pytest

from ..Code.string_calculator_kata import add


class TestStringCalculatorTDD:
    """Basis-Tests, in der Reihenfolge der TDD-Zyklen entstanden."""

    # TDD-Zyklus 1: RED von BNWK
    # TDD-Zyklus 1: GREEN von NSBG
    def test_leerer_string_ergibt_null(self):
        assert add("") == 0

    # TDD-Zyklus 2: RED von NSBG
    # TDD-Zyklus 2: GREEN von BNWK
    def test_eine_zahl_ergibt_diese_zahl(self):
        assert add("1") == 1

    # TDD-Zyklus 3: RED von BNWK
    # TDD-Zyklus 3: GREEN von NSBG
    def test_zwei_zahlen_mit_komma_ergeben_summe(self):
        assert add("1,2") == 3

    # TDD-Zyklus 4: Absicherungstest von NSBG (sofort GREEN, kein neuer Code nötig)
    def test_beliebig_viele_zahlen_ergeben_summe(self):
        assert add("1,2,3,4,5") == 15

    # TDD-Zyklus 5: RED von BNWK
    # TDD-Zyklus 5: GREEN von NSBG
    # TDD-Zyklus 5: REFACTOR von BNWK & NSBG
    def test_zeilenumbruch_als_trennzeichen(self):
        assert add("1\n2,3") == 6


class TestStringCalculatorErweitert:
    """Tests für die optionalen Erweiterungen aus dem README."""

    # TDD-Zyklus 6: RED von NSBG
    # TDD-Zyklus 6: GREEN von BNWK
    def test_negative_zahlen_werfen_value_error_mit_liste(self):
        with pytest.raises(ValueError, match=r"\[-1, -3\]"):
            add("-1,2,-3")

    # TDD-Zyklus 7: RED von BNWK
    # TDD-Zyklus 7: GREEN von NSBG
    # TDD-Zyklus 7: REFACTOR von BNWK & NSBG
    def test_zahlen_groesser_1000_werden_ignoriert(self):
        assert add("2,1001") == 2

    # TDD-Zyklus 8: Absicherungstest von NSBG (sofort GREEN, kein neuer Code nötig)
    @pytest.mark.parametrize(
        "eingabe, erwartet",
        [
            ("1000,2", 1002),
            ("1001", 0),
            ("2,1001\n3", 5),
        ],
    )
    def test_grenzwert_1000(self, eingabe, erwartet):
        assert add(eingabe) == erwartet


"""
TDD-Protokoll Team B (BNWK, NSBG)
=================================

Zyklus 1: add("") == 0             – RED: BNWK, GREEN: NSBG
          Minimal: return 0
Zyklus 2: add("1") == 1            – RED: NSBG, GREEN: BNWK
          Leerer String → 0, sonst int(numbers)
Zyklus 3: add("1,2") == 3          – RED: BNWK, GREEN: NSBG
          split(",") und sum()
Zyklus 4: add("1,2,3,4,5") == 15   – Absicherung NSBG, sofort grün
Zyklus 5: add("1\n2,3") == 6       – RED: BNWK, GREEN: NSBG
          "\n" vor dem Split durch "," ersetzt
Refactoring (BNWK & NSBG): Parsing in _parse_numbers() ausgelagert,
          Trennzeichen als Konstanten.
Zyklus 6: Negative Zahlen → ValueError mit Liste – RED: NSBG, GREEN: BNWK
Zyklus 7: Zahlen > 1000 werden ignoriert         – RED: BNWK, GREEN: NSBG
Refactoring (BNWK & NSBG): Negativ-Prüfung in _reject_negatives()
          ausgelagert, Grenze als Konstante MAX_VALUE.
Zyklus 8: Grenzwert 1000 (1000 zählt, 1001 nicht) – Absicherung NSBG,
          sofort grün.

Erkenntnisse:
- Zyklus 4 (beliebig viele Zahlen) war sofort grün, weil split() in
  Zyklus 3 schon allgemein genug war.
- Der Newline-Trenner ließ sich durch Ersetzen auf "," zurückführen,
  ohne die Summenlogik anzufassen.
- Erst nach dem Auslagern von _parse_numbers() ließen sich die
  Erweiterungen (negativ, > 1000) sauber auf der Zahlenliste einbauen.

Unterschiede zu FizzBuzz:
- FizzBuzz ist eine reine Zahl → String-Abbildung, die Zyklen fügen nur
  Fälle hinzu. Beim String Calculator wächst vor allem das Parsing, das
  Refactoring war dadurch wichtiger.
- Hier gibt es einen Fehlerfall (ValueError). Der Test prüft mit
  pytest.raises auch den Inhalt der Fehlermeldung.
"""
