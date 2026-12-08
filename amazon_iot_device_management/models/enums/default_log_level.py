from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DefaultLogLevel(str, Enum):
    """The default logging level."""

    DEBUG = "DEBUG"
    INFO = "INFO"
    ERROR = "ERROR"
    WARN = "WARN"
    DISABLED = "DISABLED"

    __str__ = str.__str__


DefaultLogLevelOrStr: TypeAlias = Annotated[DefaultLogLevel | str, open_enum_validator(DefaultLogLevel)]
