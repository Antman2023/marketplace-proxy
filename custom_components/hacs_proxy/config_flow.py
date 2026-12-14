"""Configure the proxy for Marketplace."""
from homeassistant import config_entries
from homeassistant.core import callback
import probatio as vol

from .const import CONF_ENABLE, CONF_PROXY, DOMAIN


def schema(config):
    return vol.Schema({
        vol.Required(CONF_ENABLE, default=config.get(CONF_ENABLE, True)): bool,
        vol.Required(CONF_PROXY, default=config.get(CONF_PROXY, "")): str,
    })


class ProxyFlowHandler(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        if self._async_current_entries():
            return self.async_abort(reason="single_instance_allowed")
        if user_input is not None:
            return self.async_create_entry(title="Marketplace Proxy", data=user_input)
        return self.async_show_form(step_id="user", data_schema=schema({}))

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        return ProxyOptionsFlowHandler()


class ProxyOptionsFlowHandler(config_entries.OptionsFlowWithReload):
    async def async_step_init(self, user_input=None):
        if user_input is not None:
            return self.async_create_entry(data=user_input)
        config = {**self.config_entry.data, **self.config_entry.options}
        return self.async_show_form(step_id="init", data_schema=schema(config))
