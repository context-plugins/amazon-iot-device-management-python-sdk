from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DynamicGroupStatusDescribeThingGroupResponse(str, Enum):
    """The dynamic thing group status."""

    ACTIVE = "ACTIVE"
    BUILDING = "BUILDING"
    REBUILDING = "REBUILDING"

    __str__ = str.__str__


DynamicGroupStatusDescribeThingGroupResponseOrStr: TypeAlias = Annotated[
    DynamicGroupStatusDescribeThingGroupResponse | str,
    open_enum_validator(DynamicGroupStatusDescribeThingGroupResponse),
]
