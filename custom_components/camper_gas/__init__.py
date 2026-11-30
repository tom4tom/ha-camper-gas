"""Camper Gas: Mopeka-Füllstandssensor mit Prozent, Kilogramm und Dashboard."""

import logging
from pathlib import Path

from mopeka_iot_ble import MediumType, MopekaIOTBluetoothDeviceData

from homeassistant.components.bluetooth import BluetoothScanningMode
from homeassistant.components.bluetooth.passive_update_processor import (
    PassiveBluetoothProcessorCoordinator,
)
from homeassistant.components.frontend import add_extra_js_url
from homeassistant.components.http import StaticPathConfig
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers.typing import ConfigType
from homeassistant.loader import async_get_integration

from .const import CONF_MEDIUM_TYPE, DEFAULT_MEDIUM_TYPE, DOMAIN

PLATFORMS: list[Platform] = [Platform.SENSOR]
CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)

_LOGGER = logging.getLogger(__name__)


type MopekaConfigEntry = ConfigEntry[PassiveBluetoothProcessorCoordinator]


async def async_setup(hass: HomeAssistant, config: ConfigType) -> bool:
    """Das mitgelieferte Dashboard für die Oberfläche bereitstellen."""
    datei = Path(__file__).parent / "frontend" / "dashboard.js"
    await hass.http.async_register_static_paths(
        [StaticPathConfig(f"/{DOMAIN}/dashboard.js", str(datei), False)]
    )
    integration = await async_get_integration(hass, DOMAIN)
    add_extra_js_url(hass, f"/{DOMAIN}/dashboard.js?v={integration.version}")
    return True


async def async_setup_entry(hass: HomeAssistant, entry: MopekaConfigEntry) -> None:
    """Set up Mopeka BLE device from a config entry."""
    address = entry.unique_id
    assert address is not None

    # Default sensors configured prior to the introduction of MediumType
    medium_type_str = entry.data.get(CONF_MEDIUM_TYPE, DEFAULT_MEDIUM_TYPE)
    data = MopekaIOTBluetoothDeviceData(MediumType(medium_type_str))
    coordinator = entry.runtime_data = PassiveBluetoothProcessorCoordinator(
        hass,
        _LOGGER,
        address=address,
        mode=BluetoothScanningMode.PASSIVE,
        update_method=data.update,
    )
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    # only start after all platforms have had a chance to subscribe
    entry.async_on_unload(coordinator.async_start())
    entry.async_on_unload(entry.add_update_listener(update_listener))


async def update_listener(hass: HomeAssistant, entry: MopekaConfigEntry) -> None:
    """Handle options update."""
    await hass.config_entries.async_reload(entry.entry_id)


async def async_unload_entry(hass: HomeAssistant, entry: MopekaConfigEntry) -> None:
    """Unload a config entry."""
    await hass.config_entries.async_unload_platforms_or_raise(entry, PLATFORMS)
