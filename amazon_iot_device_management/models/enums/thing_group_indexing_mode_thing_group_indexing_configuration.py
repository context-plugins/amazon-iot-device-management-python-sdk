from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ThingGroupIndexingModeThingGroupIndexingConfiguration(str, Enum):
    """Thing group indexing mode."""

    OFF = "OFF"
    ON = "ON"

    __str__ = str.__str__


ThingGroupIndexingModeThingGroupIndexingConfigurationOrStr: TypeAlias = Annotated[
    ThingGroupIndexingModeThingGroupIndexingConfiguration | str,
    open_enum_validator(ThingGroupIndexingModeThingGroupIndexingConfiguration),
]
