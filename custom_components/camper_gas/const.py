"""Konstanten der Integration Camper Gas."""

from typing import Final

from mopeka_iot_ble import MediumType

DOMAIN = "camper_gas"

CONF_MEDIUM_TYPE: Final = "medium_type"
CONF_CONTENT_KG: Final = "content_kg"
CONF_FULL_HEIGHT: Final = "full_height_mm"

DEFAULT_MEDIUM_TYPE = MediumType.PROPANE.value
DEFAULT_CONTENT_KG = 11.0
# Füllhöhe der vollen 11-kg-Flasche: Schätzung, an einer vollen Flasche nachmessen
DEFAULT_FULL_HEIGHT = 340
