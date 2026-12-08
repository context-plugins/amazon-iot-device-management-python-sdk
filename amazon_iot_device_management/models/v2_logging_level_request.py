from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.log_level_v2_logging_level_request import LogLevelV2LoggingLevelRequestOrStr
from .log_target_v2_logging_level_request import LogTargetV2LoggingLevelRequest, LogTargetV2LoggingLevelRequestDict


class V2LoggingLevelRequest(SdkBaseModel):
    log_target: LogTargetV2LoggingLevelRequest = Field(alias="logTarget")
    """A log target."""

    log_level: LogLevelV2LoggingLevelRequestOrStr = Field(alias="logLevel")
    """The log level."""


class V2LoggingLevelRequestDict(TypedDict):
    log_target: LogTargetV2LoggingLevelRequestDict
    log_level: LogLevelV2LoggingLevelRequestOrStr
