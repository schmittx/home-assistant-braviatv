"""Support to interface with universal remote control devices."""

from collections.abc import Iterable, Mapping
from typing import Any

from homeassistant.components.remote import DOMAIN as REMOTE_DOMAIN, RemoteEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator

from . import SonyBraviaEntity
from .const import ATTR_COMMAND_LIST, DATA_COORDINATOR, DOMAIN


async def async_setup_entry(
    hass: HomeAssistant,
    config_entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up a Sony BRAVIA remote entity based on a config entry."""
    entry = hass.data[DOMAIN][config_entry.entry_id]
    coordinator = entry[DATA_COORDINATOR]

    async_add_entities([SonyBraviaRemote(coordinator)], True)


class SonyBraviaRemote(RemoteEntity, SonyBraviaEntity):
    """Device that sends commands to a Sony TV."""

    def __init__(self, coordinator: DataUpdateCoordinator) -> None:
        """Initialize device."""
        super().__init__(coordinator)
        self._attr_unique_id = f"{self.device.serial}-{REMOTE_DOMAIN}"

    @property
    def is_on(self) -> bool | None:
        """Return True if entity is on."""
        return self.device.is_on

    @property
    def extra_state_attributes(self) -> Mapping[str, Any] | None:
        """Return entity specific state attributes.

        Implemented by platform classes. Convention for attribute names
        is lowercase snake_case.
        """
        attrs: dict[str, Any] = {}

        if self.device.is_on and self.device.commands:
            attrs[ATTR_COMMAND_LIST] = sorted(self.device.commands.keys())

        return attrs

    def send_command(self, command: Iterable[str], **_kwargs: Any) -> None:
        """Send commands to a device."""
        for cmd in command:
            self.device.send_command(cmd)

    def turn_on(self, **_kwargs: Any) -> None:
        """Turn the entity on."""
        self.device.power_status = True

    async def async_turn_on(self, **_kwargs: Any) -> None:
        """Turn the entity on."""
        await super().async_turn_on()
        await self.coordinator.async_request_refresh()

    def turn_off(self, **_kwargs: Any) -> None:
        """Turn the entity off."""
        self.device.power_status = False

    async def async_turn_off(self, **_kwargs: Any) -> None:
        """Turn the entity off."""
        await super().async_turn_off()
        await self.coordinator.async_request_refresh()
