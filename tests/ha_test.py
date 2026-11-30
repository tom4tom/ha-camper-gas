"""Prüft Umrechnung und Eingabemaske mit echtem Home Assistant (im Container, ohne etwas einzurichten).

Läuft im Container von Home Assistant. Erwartet die Integration unter /tmp/camper_gas_test/camper_gas.
"""
import sys

sys.path.insert(0, "/tmp/camper_gas_test")
import probatio
from home_assistant_bluetooth import BluetoothServiceInfo
from homeassistant.helpers import config_validation as cv
from mopeka_iot_ble import MediumType, MopekaIOTBluetoothDeviceData

import camper_gas  # noqa: F401
from camper_gas.config_flow import async_generate_schema
from camper_gas.sensor import sensor_update_to_bluetooth_data_update as wandle


def paket(roh_hoehe, qualitaet):
    """Nachgebautes Werbepaket eines Pro Check (kein echtes Messpaket)."""
    daten = bytes([3, 96, 40, roh_hoehe & 0xFF, ((roh_hoehe >> 8) & 0x3F) | (qualitaet << 6),
                   0xAA, 0xBB, 0xCC, 1, 2])
    return BluetoothServiceInfo(name="", address="AA:BB:CC:DD:EE:FF", rssi=-60, manufacturer_data={89: daten},
                                service_uuids=["0000fee5-0000-1000-8000-00805f9b34fb"], service_data={},
                                source="local")


parser = MopekaIOTBluetoothDeviceData(MediumType.PROPANE)
for qualitaet in (3, 0):
    update = wandle({"content_kg": 11, "full_height_mm": 340}, parser.update(paket(300, qualitaet)))
    werte = {k.key: v for k, v in update.entity_data.items()}
    print("Qualität", qualitaet, {k: werte.get(k) for k in ("tank_level", "fill_level", "content")})
    assert {k.key for k in update.entity_descriptions} >= {"fill_level", "content", "tank_level"}
    assert update.entity_names == {}
    if qualitaet:
        hoehe = werte["tank_level"]
        assert werte["fill_level"] == round(min(hoehe / 340, 1) * 100)
        assert werte["content"] == round(min(hoehe / 340, 1) * 11, 1)
    else:
        assert werte["fill_level"] is None and werte["content"] is None

felder = probatio.to_field_list(async_generate_schema(), custom_serializer=cv.custom_serializer)
print([(f["name"], f.get("default")) for f in felder])
assert async_generate_schema()({"content_kg": "5", "full_height_mm": "300"})["content_kg"] == 5.0
print("HA-Test ok")
