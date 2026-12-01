import esphome.codegen as cg
from esphome.components import switch
import esphome.config_validation as cv
from esphome.const import ICON_BRIGHTNESS_6
from esphome.types import ConfigType

from .climate import AirConditioner

CODEOWNERS = ["@dudanov"]

CONF_MIDEA_ID = "midea_id"
CONF_DISPLAY_LIGHT = "display_light"

CONFIG_SCHEMA = cv.Schema(
    {
        cv.GenerateID(CONF_MIDEA_ID): cv.use_id(AirConditioner),
        cv.Optional(CONF_DISPLAY_LIGHT): switch.switch_schema(
            switch.ApplySwitch,
            icon=ICON_BRIGHTNESS_6,
            # The appliance reports the display state, so there is nothing to restore
            default_restore_mode="DISABLED",
        ),
    }
)


async def to_code(config: ConfigType) -> None:
    hub = await cg.get_variable(config[CONF_MIDEA_ID])
    switches = switch.sub_switches(config, parent=hub)
    await switches(
        CONF_DISPLAY_LIGHT,
        hub.set_display_light_switch,
        apply="set_display_light(state)",
    )
