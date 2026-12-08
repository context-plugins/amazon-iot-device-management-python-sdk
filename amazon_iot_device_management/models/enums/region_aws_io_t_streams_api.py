from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RegionAwsIoTStreamsApi(str, Enum):
    CN_NORTH_1 = "cn-north-1"
    CN_NORTHWEST_1 = "cn-northwest-1"

    __str__ = str.__str__


RegionAwsIoTStreamsApiOrStr: TypeAlias = Annotated[
    RegionAwsIoTStreamsApi | str, open_enum_validator(RegionAwsIoTStreamsApi)
]
