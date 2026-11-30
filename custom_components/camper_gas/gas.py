"""Rechnung von der Füllhöhe zu Prozent und Kilogramm (ohne Home Assistant, deshalb einzeln testbar).

Die Rechnung ist linear. Der gewölbte Boden und Deckel der Flasche sind nicht berücksichtigt.
"""
from __future__ import annotations


def anteil(hoehe_mm: float | None, voll_mm: float) -> float | None:
    """Füllanteil 0 bis 1. Ohne brauchbare Messung (Höhe None) kommt None zurück."""
    if hoehe_mm is None or voll_mm <= 0:
        return None
    return min(max(hoehe_mm / voll_mm, 0.0), 1.0)


def fuellstand_prozent(hoehe_mm: float | None, voll_mm: float) -> int | None:
    a = anteil(hoehe_mm, voll_mm)
    return None if a is None else round(a * 100)


def inhalt_kg(hoehe_mm: float | None, voll_mm: float, fuellgewicht_kg: float) -> float | None:
    a = anteil(hoehe_mm, voll_mm)
    return None if a is None else round(a * fuellgewicht_kg, 1)
