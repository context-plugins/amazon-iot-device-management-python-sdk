from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogTargetTypeLogTarget(str, Enum):
    """The target type."""

    DEFAULT = "DEFAULT"
    THING_GROUP = "THING_GROUP"
    CLIENT_ID = "CLIENT_ID"
    SOURCE_IP = "SOURCE_IP"
    PRINCIPAL_ID = "PRINCIPAL_ID"

    __str__ = str.__str__


LogTargetTypeLogTargetOrStr: TypeAlias = Annotated[
    LogTargetTypeLogTarget | str, open_enum_validator(LogTargetTypeLogTarget)
]
