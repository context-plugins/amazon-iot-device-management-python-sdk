from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogLevelGetLoggingOptionsResponse(str, Enum):
    """The logging level."""

    DEBUG = "DEBUG"
    INFO = "INFO"
    ERROR = "ERROR"
    WARN = "WARN"
    DISABLED = "DISABLED"

    __str__ = str.__str__


LogLevelGetLoggingOptionsResponseOrStr: TypeAlias = Annotated[
    LogLevelGetLoggingOptionsResponse | str, open_enum_validator(LogLevelGetLoggingOptionsResponse)
]
