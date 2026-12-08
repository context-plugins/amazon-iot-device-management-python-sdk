from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IndexStatusDescribeIndexResponse(str, Enum):
    """The index status."""

    ACTIVE = "ACTIVE"
    BUILDING = "BUILDING"
    REBUILDING = "REBUILDING"

    __str__ = str.__str__


IndexStatusDescribeIndexResponseOrStr: TypeAlias = Annotated[
    IndexStatusDescribeIndexResponse | str, open_enum_validator(IndexStatusDescribeIndexResponse)
]
