from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeviceDefenderIndexingMode(str, Enum):
    OFF = "OFF"
    VIOLATIONS = "VIOLATIONS"

    __str__ = str.__str__


DeviceDefenderIndexingModeOrStr: TypeAlias = Annotated[
    DeviceDefenderIndexingMode | str, open_enum_validator(DeviceDefenderIndexingMode)
]
