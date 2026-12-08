"""Station selection and polling options."""

from __future__ import annotations

from typing import Any

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.core import callback
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers import selector

from .api import CannotConnect, PogodaByClient
from .const import (
    CONF_INTERVAL, CONF_MAX_OBSERVATION_AGE, CONF_REQUEST_TIMEOUT, CONF_STATION,
    DEFAULT_INTERVAL, DEFAULT_MAX_OBSERVATION_AGE, DEFAULT_REQUEST_TIMEOUT, DOMAIN,
    MAX_INTERVAL, MAX_MAX_OBSERVATION_AGE, MAX_REQUEST_TIMEOUT,
    MIN_INTERVAL, MIN_MAX_OBSERVATION_AGE, MIN_REQUEST_TIMEOUT,
)
from .parser import InvalidData, Station

TIMEOUT_SCHEMA = vol.All(int, vol.Range(min=MIN_REQUEST_TIMEOUT, max=MAX_REQUEST_TIMEOUT))


class PogodaByConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Allow multiple stations, while preventing duplicate station entries."""

    VERSION = 1

    def __init__(self) -> None:
        self._catalog: dict[str, dict[str, Station]] | None = None
        self._show_all = False
        self._request_timeout = DEFAULT_REQUEST_TIMEOUT

    def _client(self) -> PogodaByClient:
        return PogodaByClient(async_get_clientsession(self.hass), request_timeout=self._request_timeout)

    async def async_step_user(self, user_input: dict[str, Any] | None = None):
        return await self._station_form(user_input)

    async def async_step_all_stations(self, user_input: dict[str, Any] | None = None):
        return await self._station_form(user_input)

    async def _station_form(self, user_input):
        errors: dict[str, str] = {}
        scope_changed = False
        had_catalog = self._catalog is not None
        if user_input is not None:
            show_all = user_input.get("show_all_stations", False)
            scope_changed = self._show_all != show_all
            self._show_all = show_all
            timeout = user_input.get(CONF_REQUEST_TIMEOUT, self._request_timeout)
            if type(timeout) is int and MIN_REQUEST_TIMEOUT <= timeout <= MAX_REQUEST_TIMEOUT:
                self._request_timeout = timeout
            else:
                errors[CONF_REQUEST_TIMEOUT] = "invalid_request_timeout"
        if self._catalog is None and not errors:
            try:
                self._catalog = await self._client().async_catalog()
            except CannotConnect:
                errors["base"] = "cannot_connect"
            except InvalidData:
                errors["base"] = "invalid_data"

        stations = {
            f"{station.country}_{station.station_id}": station
            for country, rows in (self._catalog or {}).items()
            if self._show_all or country == "BY"
            for station in rows.values()
        }
        if user_input is not None and had_catalog and not scope_changed and not errors:
            station = stations.get(user_input.get(CONF_STATION))
            if station is None:
                errors[CONF_STATION] = "invalid_station"
            else:
                await self.async_set_unique_id(f"{station.country}_{station.station_id}")
                self._abort_if_unique_id_configured()
                try:
                    await self._client().async_observation(station.station_id)
                except CannotConnect:
                    errors["base"] = "cannot_connect"
                except InvalidData:
                    errors["base"] = "no_weather"
                else:
                    return self.async_create_entry(
                        title=f"{station.name} ({station.country}, {station.station_id})",
                        data=station.as_dict(),
                        options={CONF_REQUEST_TIMEOUT: self._request_timeout},
                    )

        fields = {}
        if stations:
            choices = [
                selector.SelectOptionDict(value=key, label=f"{station.name} [{key}]")
                for key, station in sorted(stations.items(), key=lambda item: (item[1].name.casefold(), item[0]))
            ]
            # An empty selection allows submitting just the catalogue filter.
            fields[vol.Optional(CONF_STATION)] = selector.SelectSelector(
                selector.SelectSelectorConfig(options=choices, mode=selector.SelectSelectorMode.DROPDOWN)
            )
        elif self._catalog is not None:
            errors["base"] = "no_belarus_stations"
        fields[vol.Required("show_all_stations", default=self._show_all)] = bool
        fields[vol.Required(CONF_REQUEST_TIMEOUT, default=self._request_timeout)] = TIMEOUT_SCHEMA
        return self.async_show_form(
            step_id="all_stations" if self._show_all else "user",
            data_schema=vol.Schema(fields),
            errors=errors,
        )

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        return PogodaByOptionsFlow()


class PogodaByOptionsFlow(config_entries.OptionsFlow):
    """Configure polling, request timeout and observation freshness."""

    async def async_step_init(self, user_input: dict[str, Any] | None = None):
        errors: dict[str, str] = {}
        if user_input is not None:
            # Validate submitted values as well as the displayed form schema.
            # Reject booleans and fractions instead of silently truncating.
            for key, minimum, maximum in (
                (CONF_INTERVAL, MIN_INTERVAL, MAX_INTERVAL),
                (CONF_MAX_OBSERVATION_AGE, MIN_MAX_OBSERVATION_AGE, MAX_MAX_OBSERVATION_AGE),
                (CONF_REQUEST_TIMEOUT, MIN_REQUEST_TIMEOUT, MAX_REQUEST_TIMEOUT),
            ):
                value = user_input.get(key)
                if type(value) is not int or not minimum <= value <= maximum:
                    errors[key] = "invalid_interval" if key == CONF_INTERVAL else f"invalid_{key}"
            if not errors:
                return self.async_create_entry(title="", data={**self.config_entry.options, **user_input})
        return self.async_show_form(
            step_id="init",
            data_schema=vol.Schema({
                vol.Required(CONF_INTERVAL, default=self.config_entry.options.get(CONF_INTERVAL, DEFAULT_INTERVAL)):
                    vol.All(int, vol.Range(min=MIN_INTERVAL, max=MAX_INTERVAL)),
                vol.Required(CONF_MAX_OBSERVATION_AGE, default=self.config_entry.options.get(
                    CONF_MAX_OBSERVATION_AGE, DEFAULT_MAX_OBSERVATION_AGE,
                )): vol.All(int, vol.Range(min=MIN_MAX_OBSERVATION_AGE, max=MAX_MAX_OBSERVATION_AGE)),
                vol.Required(CONF_REQUEST_TIMEOUT, default=self.config_entry.options.get(
                    CONF_REQUEST_TIMEOUT, DEFAULT_REQUEST_TIMEOUT,
                )): TIMEOUT_SCHEMA,
            }),
            errors=errors,
        )
