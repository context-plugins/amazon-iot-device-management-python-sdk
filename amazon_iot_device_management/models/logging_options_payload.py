from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_level_logging_options_payload import LogLevelLoggingOptionsPayloadOrStr


class LoggingOptionsPayload(SdkBaseModel):
    """Describes the logging options payload."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    log_level: Optional[LogLevelLoggingOptionsPayloadOrStr] = Field(default=UNSET, alias="logLevel")


class LoggingOptionsPayloadDict(TypedDict):
    role_arn: NotRequired[str]
    log_level: NotRequired[LogLevelLoggingOptionsPayloadOrStr]
