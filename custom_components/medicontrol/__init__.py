from __future__ import annotations

from homeassistant.components import persistent_notification
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

from .const import DOMAIN, NOTIFICATION_ID

MENSAJE = (
  "MediControl ya se conecta solo mediante MQTT y esta integración antigua ya no hace falta.\n\n"
  "1. Entra en Ajustes > Dispositivos y servicios, abre MediControl (la integración de HACS) y elimínala.\n"
  "2. En HACS puedes eliminar también el repositorio MediControl.\n"
  "3. Tu pastillero seguirá apareciendo en la integración MQTT, con sus sensores y botones.\n\n"
  "Guía y panel: https://github.com/NeoDesarrollos/MediControl-HomeAssistant"
)


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
  persistent_notification.async_create(
    hass,
    MENSAJE,
    title="MediControl: integración antigua",
    notification_id=NOTIFICATION_ID,
  )
  return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
  persistent_notification.async_dismiss(hass, NOTIFICATION_ID)
  return True
