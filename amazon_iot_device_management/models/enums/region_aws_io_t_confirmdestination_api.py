from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RegionAwsIoTConfirmdestinationApi(str, Enum):
    CN_NORTH_1 = "cn-north-1"
    CN_NORTHWEST_1 = "cn-northwest-1"

    __str__ = str.__str__


RegionAwsIoTConfirmdestinationApiOrStr: TypeAlias = Annotated[
    RegionAwsIoTConfirmdestinationApi | str, open_enum_validator(RegionAwsIoTConfirmdestinationApi)
]
