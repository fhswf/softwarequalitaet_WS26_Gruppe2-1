# Implementiert von: CSKK, VRGA

"""
Tests für die FizzBuzz-Kata (Team A)
====================================

FizzBuzz-Regeln:
- Zahl durch 3 teilbar → "Fizz"
- Zahl durch 5 teilbar → "Buzz"
- Zahl durch 3 UND 5 teilbar → "FizzBuzz"
- Sonst → Zahl als String

TDD-Prozess: RED → GREEN → REFACTOR → wiederholen!
"""

import pytest

from ..Code.fizzbuzz_kata import fizzbuzz


class TestFizzBuzzTDD:
    """Basis-Tests, in der Reihenfolge der TDD-Zyklen entstanden."""

    # TDD-Zyklus 1: RED von CSKK
    # TDD-Zyklus 1: GREEN von VRGA
    def test_eins_ergibt_eins(self):
        assert fizzbuzz(1) == "1"

    # TDD-Zyklus 2: RED von VRGA
    # TDD-Zyklus 2: GREEN von CSKK
    def test_zwei_ergibt_zwei(self):
        assert fizzbuzz(2) == "2"

    # TDD-Zyklus 3: RED von CSKK
    # TDD-Zyklus 3: GREEN von VRGA
    def test_drei_ergibt_fizz(self):
        assert fizzbuzz(3) == "Fizz"

    # TDD-Zyklus 4: RED von VRGA
    # TDD-Zyklus 4: GREEN von CSKK
    def test_fuenf_ergibt_buzz(self):
        assert fizzbuzz(5) == "Buzz"

    # TDD-Zyklus 5: RED von CSKK
    # TDD-Zyklus 5: GREEN von VRGA
    # TDD-Zyklus 5: REFACTOR von CSKK & VRGA
    def test_fuenfzehn_ergibt_fizzbuzz(self):
        assert fizzbuzz(15) == "FizzBuzz"


class TestFizzBuzzErweitert:
    """Absicherungstests nach dem Refactoring (sofort grün, kein neuer Code nötig)."""

    # TDD-Zyklus 6: Absicherungstest von VRGA (sofort GREEN, kein neuer Code nötig)
    @pytest.mark.parametrize(
        "zahl, erwartet",
        [
            (6, "Fizz"),
            (9, "Fizz"),
            (10, "Buzz"),
            (20, "Buzz"),
            (30, "FizzBuzz"),
            (45, "FizzBuzz"),
            (7, "7"),
            (98, "98"),
        ],
    )
    def test_weitere_vielfache(self, zahl, erwartet):
        assert fizzbuzz(zahl) == erwartet

    # TDD-Zyklus 7: Absicherungstest von CSKK (sofort GREEN, kein neuer Code nötig)
    def test_folge_eins_bis_fuenfzehn(self):
        erwartet = "1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz".split()
        assert [fizzbuzz(n) for n in range(1, 16)] == erwartet

    # TDD-Zyklus 8: Absicherungstest von VRGA (sofort GREEN, kein neuer Code nötig)
    @pytest.mark.parametrize(
        "zahl, erwartet",
        [
            (999_999, "Fizz"),
            (1_000_000, "Buzz"),
            (3_000_000, "FizzBuzz"),
            (1_000_001, "1000001"),
        ],
    )
    def test_grosse_zahlen(self, zahl, erwartet):
        assert fizzbuzz(zahl) == erwartet


"""
TDD-Protokoll Team A (CSKK, VRGA)
=================================

Zyklus 1: fizzbuzz(1) == "1"          – RED: CSKK, GREEN: VRGA
          Minimal: return "1"
Zyklus 2: fizzbuzz(2) == "2"          – RED: VRGA, GREEN: CSKK
          Triangulation: return str(n)
Zyklus 3: fizzbuzz(3) == "Fizz"       – RED: CSKK, GREEN: VRGA
          if n % 3 == 0: return "Fizz"
Zyklus 4: fizzbuzz(5) == "Buzz"       – RED: VRGA, GREEN: CSKK
          if n % 5 == 0: return "Buzz"
Zyklus 5: fizzbuzz(15) == "FizzBuzz"  – RED: CSKK, GREEN: VRGA
          Sonderfall n % 15 vor die anderen Prüfungen gestellt
Refactoring (CSKK & VRGA): Sonderfall n % 15 entfernt, Ergebnis wird aus
          "Fizz" und "Buzz" zusammengesetzt (result or str(n)).
Zyklus 6–8: Absicherung (weitere Vielfache, Folge 1–15, große Zahlen),
          sofort grün, kein neuer Produktivcode.

Erkenntnisse:
- Mit einer Kaskade aus return-Anweisungen muss 15 vor 3 und 5 geprüft
  werden. Erst der String-Aufbau im Refactoring macht die Reihenfolge egal.
- Zyklus 2 hat den Schritt vom festen "1" zu str(n) erzwungen.
- Die Tests nach dem Refactoring waren sofort grün: Sie sichern das
  Verhalten ab, treiben aber keinen neuen Code mehr.
"""
