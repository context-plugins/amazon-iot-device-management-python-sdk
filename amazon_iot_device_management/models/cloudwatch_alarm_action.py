from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CloudwatchAlarmAction(SdkBaseModel):
    """Describes an action that updates a CloudWatch alarm."""

    role_arn: str = Field(alias="roleArn")
    alarm_name: str = Field(alias="alarmName")
    state_reason: str = Field(alias="stateReason")
    state_value: str = Field(alias="stateValue")


class CloudwatchAlarmActionDict(TypedDict):
    role_arn: str
    alarm_name: str
    state_reason: str
    state_value: str
