from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DynamicGroupStatus(str, Enum):
    ACTIVE = "ACTIVE"
    BUILDING = "BUILDING"
    REBUILDING = "REBUILDING"

    __str__ = str.__str__


DynamicGroupStatusOrStr: TypeAlias = Annotated[DynamicGroupStatus | str, open_enum_validator(DynamicGroupStatus)]
