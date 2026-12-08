from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AlertTarget(SdkBaseModel):
    """A structure containing the alert target ARN and the role ARN."""

    alert_target_arn: str = Field(alias="alertTargetArn")
    role_arn: str = Field(alias="roleArn")


class AlertTargetDict(TypedDict):
    alert_target_arn: str
    role_arn: str
