from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ThingIndexingMode(str, Enum):
    OFF = "OFF"
    REGISTRY = "REGISTRY"
    REGISTRY_AND_SHADOW = "REGISTRY_AND_SHADOW"

    __str__ = str.__str__


ThingIndexingModeOrStr: TypeAlias = Annotated[ThingIndexingMode | str, open_enum_validator(ThingIndexingMode)]
