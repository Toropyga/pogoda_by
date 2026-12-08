"""Current weather observations from the station coordinator."""

import re

from homeassistant.components.weather import WeatherEntity
from homeassistant.const import UnitOfLength, UnitOfPressure, UnitOfSpeed, UnitOfTemperature
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import CONF_COUNTRY, CONF_STATION
from .device import station_device_info


async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities([PogodaByWeather(entry.runtime_data)])


def weather_condition(description):
    """Translate reported Russian conditions to Home Assistant states."""
    text = (description or "").lower().replace("ё", "е")
    text = re.sub(r"\bбез\s+(дождя|снега|грозы|града|тумана)\b", "", text)
    rain = any(word in text for word in ("дожд", "лив", "морос"))
    snow = any(word in text for word in ("снег", "снеж"))
    if "гроз" in text:
        return "lightning-rainy" if rain else "lightning"
    if "град" in text:
        return "hail"
    if snow:
        return "snowy-rainy" if rain else "snowy"
    if "ливень" in text or "сильный дожд" in text:
        return "pouring"
    if rain:
        return "rainy"
    if "туман" in text or "дымка" in text:
        return "fog"
    if any(word in text for word in ("малооблач", "переменн", "прояснен", "небольшая облач")):
        return "partlycloudy"
    if "ясная ночь" in text:
        return "clear-night"
    if "безоблач" in text or "ясно" in text:
        return "sunny"
    if re.search(r"изменение количества облаков в последний час,?\s+(?:увеличивалось|уменьшалось)\b", text):
        return "cloudy"
    if "облач" in text or "пасмур" in text:
        return "cloudy"
    return None


class PogodaByWeather(CoordinatorEntity, WeatherEntity):
    """The primary entity of a station, updated alongside its sensors."""

    _attr_has_entity_name = True
    _attr_name = None
    _attr_native_temperature_unit = UnitOfTemperature.CELSIUS
    _attr_native_pressure_unit = UnitOfPressure.HPA
    _attr_native_wind_speed_unit = UnitOfSpeed.METERS_PER_SECOND
    _attr_native_visibility_unit = UnitOfLength.KILOMETERS

    def __init__(self, coordinator):
        super().__init__(coordinator)
        station = coordinator.station
        self._attr_unique_id = f"{station[CONF_COUNTRY]}_{station[CONF_STATION]}_weather"
        self._attr_device_info = station_device_info(station)
        self._attr_extra_state_attributes = {
            **station, "observation_url": self._attr_device_info["configuration_url"]
        }

    @property
    def available(self):
        return super().available and self.coordinator.freshness == "fresh"

    def _value(self, key):
        data = self.coordinator.data
        return data.values.get(key) if data is not None else None

    @property
    def condition(self):
        return weather_condition(self._value("condition"))

    @property
    def native_temperature(self):
        return self._value("temperature")

    @property
    def native_pressure(self):
        return self._value("pressure")

    @property
    def humidity(self):
        return self._value("humidity")

    @property
    def native_wind_speed(self):
        return self._value("wind_speed")

    @property
    def native_wind_gust_speed(self):
        return self._value("wind_gust")

    @property
    def native_visibility(self):
        return self._value("visibility")

    @property
    def wind_bearing(self):
        direction = self._value("wind_direction")
        return {
            "северный": 0, "северо-восточный": 45, "восточный": 90,
            "юго-восточный": 135, "южный": 180, "юго-западный": 225,
            "западный": 270, "северо-западный": 315,
        }.get((direction or "").strip().lower())
