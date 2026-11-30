"""Prüft die Rechnung. Aufruf: python tests/test_gas.py"""
import importlib.util
import pathlib

datei = pathlib.Path(__file__).parents[1] / "custom_components" / "camper_gas" / "gas.py"
spec = importlib.util.spec_from_file_location("gas", datei)
gas = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gas)

# Erste Messung an der Flasche (28.11.2026): 146 mm bei geschätzten 340 mm
assert gas.fuellstand_prozent(146, 340) == 43
assert gas.inhalt_kg(146, 340, 11) == 4.7
assert gas.fuellstand_prozent(0, 340) == 0 and gas.inhalt_kg(0, 340, 11) == 0
assert gas.fuellstand_prozent(400, 340) == 100 and gas.inhalt_kg(400, 340, 11) == 11
assert gas.fuellstand_prozent(None, 340) is None and gas.inhalt_kg(None, 340, 11) is None
assert gas.fuellstand_prozent(100, 0) is None
print("alle Tests ok")
