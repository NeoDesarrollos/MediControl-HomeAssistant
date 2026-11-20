from __future__ import annotations

from homeassistant import config_entries
from homeassistant.data_entry_flow import FlowResult

from .const import DOMAIN


class MediControlConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
  VERSION = 1

  async def async_step_user(self, user_input: dict | None = None) -> FlowResult:
    return self.async_abort(reason="no_necesaria")
