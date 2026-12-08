from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NamedShadowIndexingMode(str, Enum):
    OFF = "OFF"
    ON = "ON"

    __str__ = str.__str__


NamedShadowIndexingModeOrStr: TypeAlias = Annotated[
    NamedShadowIndexingMode | str, open_enum_validator(NamedShadowIndexingMode)
]
