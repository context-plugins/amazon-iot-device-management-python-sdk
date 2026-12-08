from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_level_get_v2_logging_options_response import LogLevelGetV2LoggingOptionsResponseOrStr


class GetV2LoggingOptionsResponse(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    default_log_level: Optional[LogLevelGetV2LoggingOptionsResponseOrStr] = Field(
        default=UNSET, alias="defaultLogLevel"
    )
    disable_all_logs: Optional[bool] = Field(default=UNSET, alias="disableAllLogs")


class GetV2LoggingOptionsResponseDict(TypedDict):
    role_arn: NotRequired[str]
    default_log_level: NotRequired[LogLevelGetV2LoggingOptionsResponseOrStr]
    disable_all_logs: NotRequired[bool]
