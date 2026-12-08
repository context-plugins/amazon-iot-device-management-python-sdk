from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_level_get_logging_options_response import LogLevelGetLoggingOptionsResponseOrStr


class GetLoggingOptionsResponse(SdkBaseModel):
    """The output from the GetLoggingOptions operation."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    log_level: Optional[LogLevelGetLoggingOptionsResponseOrStr] = Field(default=UNSET, alias="logLevel")


class GetLoggingOptionsResponseDict(TypedDict):
    role_arn: NotRequired[str]
    log_level: NotRequired[LogLevelGetLoggingOptionsResponseOrStr]
