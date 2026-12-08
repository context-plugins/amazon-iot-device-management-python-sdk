from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogLevelGetV2LoggingOptionsResponse(str, Enum):
    """The default log level."""

    DEBUG = "DEBUG"
    INFO = "INFO"
    ERROR = "ERROR"
    WARN = "WARN"
    DISABLED = "DISABLED"

    __str__ = str.__str__


LogLevelGetV2LoggingOptionsResponseOrStr: TypeAlias = Annotated[
    LogLevelGetV2LoggingOptionsResponse | str, open_enum_validator(LogLevelGetV2LoggingOptionsResponse)
]
