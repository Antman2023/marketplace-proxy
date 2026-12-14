"""Use a dedicated proxied HTTP session for the built-in Marketplace."""
from __future__ import annotations

import logging
from urllib.parse import urlsplit

from homeassistant.config_entries import (
    ConfigEntryState, SIGNAL_CONFIG_ENTRY_CHANGED,
)
from homeassistant.core import callback
from homeassistant.exceptions import ConfigEntryError
from homeassistant.helpers.aiohttp_client import async_create_clientsession
from homeassistant.helpers.dispatcher import async_dispatcher_connect

from .const import CONF_ENABLE, CONF_PROXY, MARKETPLACE

_LOGGER = logging.getLogger(__name__)


class Binding:
    """Replace only the references held by the Marketplace, never the shared session."""

    def __init__(self, session):
        self.session = session
        self.originals = []

    def attach(self, manager):
        slots = [
            (manager, "session"),
            (manager.data_client, "_session"),
            (manager.githubapi, "_session"),
            (manager.githubapi._client, "_session"),
        ]
        if self.originals and self.originals[0][0] is manager:
            return
        originals = [(obj, attr, getattr(obj, attr)) for obj, attr in slots]
        self.restore()
        self.originals = originals
        for obj, attr in slots:
            setattr(obj, attr, self.session)
        _LOGGER.info("Marketplace proxy attached to catalog, downloads and GitHub API")

    def restore(self):
        for obj, attr, original in self.originals:
            if getattr(obj, attr) is self.session:
                setattr(obj, attr, original)
        self.originals.clear()


async def async_setup_entry(hass, entry):
    config = {**entry.data, **entry.options}
    entry.runtime_data = None
    if not config.get(CONF_ENABLE):
        return True
    proxy = config.get(CONF_PROXY, "").strip()
    try:
        url = urlsplit(proxy)
        valid = url.scheme in ("http", "https") and url.hostname and url.port
    except ValueError:
        valid = False
    if not valid:
        raise ConfigEntryError("Expected a proxy URL with HTTP(S) scheme, host and port")

    session = async_create_clientsession(hass, proxy=proxy)
    entry.runtime_data = binding = Binding(session)
    entry.async_on_unload(binding.restore)

    @callback
    def changed(_change, target):
        if target.domain != MARKETPLACE:
            return
        if target.state is ConfigEntryState.LOADED:
            binding.attach(target.runtime_data)
        elif target.state is ConfigEntryState.NOT_LOADED:
            binding.restore()

    entry.async_on_unload(async_dispatcher_connect(
        hass, SIGNAL_CONFIG_ENTRY_CHANGED, changed))
    for target in hass.config_entries.async_entries(MARKETPLACE):
        changed(None, target)
    return True


async def async_unload_entry(hass, entry):
    if entry.runtime_data:
        entry.runtime_data.restore()
    return True
