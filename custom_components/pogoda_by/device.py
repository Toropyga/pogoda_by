"""Shared station device identity."""

from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo

from .const import CONF_COUNTRY, CONF_STATION, DOMAIN


def station_device_info(station) -> DeviceInfo:
    identity = f"{station[CONF_COUNTRY]}_{station[CONF_STATION]}"
    return DeviceInfo(
        identifiers={(DOMAIN, identity)},
        name=f"Pogoda.by {station['name']}",
        manufacturer="Белгидромет",
        model="Weather observation station",
        entry_type=DeviceEntryType.SERVICE,
        configuration_url=f"https://pogoda.by/observation/meteo-observation/{station[CONF_STATION]}",
    )
