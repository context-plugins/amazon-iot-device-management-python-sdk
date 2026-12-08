from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogLevelEnableIoTLoggingParams(str, Enum):
    """Specifies the type of information to be logged."""

    DEBUG = "DEBUG"
    INFO = "INFO"
    ERROR = "ERROR"
    WARN = "WARN"
    DISABLED = "DISABLED"

    __str__ = str.__str__


LogLevelEnableIoTLoggingParamsOrStr: TypeAlias = Annotated[
    LogLevelEnableIoTLoggingParams | str, open_enum_validator(LogLevelEnableIoTLoggingParams)
]
