from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeviceDefenderIndexingModeThingIndexingConfiguration(str, Enum):
    """<p>Device Defender indexing mode. Valid values are:</p> <ul> <li> <p>VIOLATIONS – Your thing index contains
    Device Defender violations. To enable Device Defender indexing, <i>deviceDefenderIndexingMode</i> must not be set to
    OFF.</p> </li> <li> <p>OFF - Device Defender indexing is disabled.</p> </li> </ul> <p>For more information about
    Device Defender violations, see <a
    href="https://docs.aws.amazon.com/iot/latest/developerguide/device-defender-detect.html">Device Defender Detect.</a>
    </p>"""

    OFF = "OFF"
    VIOLATIONS = "VIOLATIONS"

    __str__ = str.__str__


DeviceDefenderIndexingModeThingIndexingConfigurationOrStr: TypeAlias = Annotated[
    DeviceDefenderIndexingModeThingIndexingConfiguration | str,
    open_enum_validator(DeviceDefenderIndexingModeThingIndexingConfiguration),
]
