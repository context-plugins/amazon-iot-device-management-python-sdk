from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AuditNotificationTarget(SdkBaseModel):
    """Information about the targets to which audit notifications are sent."""

    target_arn: Optional[str] = Field(default=UNSET, alias="targetArn")
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    enabled: Optional[bool] = UNSET


class AuditNotificationTargetDict(TypedDict):
    target_arn: NotRequired[str]
    role_arn: NotRequired[str]
    enabled: NotRequired[bool]
