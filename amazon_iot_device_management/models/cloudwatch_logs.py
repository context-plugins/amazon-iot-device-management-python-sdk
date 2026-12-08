from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CloudwatchLogs(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    log_group_name: str = Field(alias="logGroupName")
    batch_mode: Optional[bool] = Field(default=UNSET, alias="batchMode")


class CloudwatchLogsDict(TypedDict):
    role_arn: str
    log_group_name: str
    batch_mode: NotRequired[bool]
