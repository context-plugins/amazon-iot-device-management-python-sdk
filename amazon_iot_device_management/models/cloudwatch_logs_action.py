from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CloudwatchLogsAction(SdkBaseModel):
    """Describes an action that sends data to CloudWatch Logs."""

    role_arn: str = Field(alias="roleArn")
    log_group_name: str = Field(alias="logGroupName")
    batch_mode: Optional[bool] = Field(default=UNSET, alias="batchMode")


class CloudwatchLogsActionDict(TypedDict):
    role_arn: str
    log_group_name: str
    batch_mode: NotRequired[bool]
