from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RegionAwsIoTV2LoggingLevelApi(str, Enum):
    CN_NORTH_1 = "cn-north-1"
    CN_NORTHWEST_1 = "cn-northwest-1"

    __str__ = str.__str__


RegionAwsIoTV2LoggingLevelApiOrStr: TypeAlias = Annotated[
    RegionAwsIoTV2LoggingLevelApi | str, open_enum_validator(RegionAwsIoTV2LoggingLevelApi)
]
