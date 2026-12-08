from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DimensionType(str, Enum):
    TOPIC_FILTER = "TOPIC_FILTER"

    __str__ = str.__str__


DimensionTypeOrStr: TypeAlias = Annotated[DimensionType | str, open_enum_validator(DimensionType)]
