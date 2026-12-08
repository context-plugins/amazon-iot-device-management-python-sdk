from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NamedShadowIndexingModeThingIndexingConfiguration(str, Enum):
    """<p>Named shadow indexing mode. Valid values are:</p> <ul> <li> <p>ON – Your thing index contains named shadow. To
    enable thing named shadow indexing, <i>namedShadowIndexingMode</i> must not be set to OFF.</p> </li> <li> <p>OFF -
    Named shadow indexing is disabled.</p> </li> </ul> <p>For more information about Shadows, see <a
    href="https://docs.aws.amazon.com/iot/latest/developerguide/iot-device-shadows.html">IoT Device Shadow service.</a>
    </p>"""

    OFF = "OFF"
    ON = "ON"

    __str__ = str.__str__


NamedShadowIndexingModeThingIndexingConfigurationOrStr: TypeAlias = Annotated[
    NamedShadowIndexingModeThingIndexingConfiguration | str,
    open_enum_validator(NamedShadowIndexingModeThingIndexingConfiguration),
]
