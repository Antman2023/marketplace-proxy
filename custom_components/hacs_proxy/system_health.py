"""Report proxy status without disclosing the URL."""
from homeassistant.core import callback
from .const import DOMAIN


@callback
def async_register(hass, register):
    register.async_register_info(system_health_info)


async def system_health_info(hass):
    return {"proxied": any(
        getattr(getattr(entry, "runtime_data", None), "originals", None)
        for entry in hass.config_entries.async_entries(DOMAIN)
    )}
