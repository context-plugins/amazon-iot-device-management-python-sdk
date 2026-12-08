from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkTypedExtrasModel
from .audit_notification_target import AuditNotificationTarget, AuditNotificationTargetDict


class AuditNotificationTargetConfigurations(SdkTypedExtrasModel):
    target_arn: Optional[str] = Field(default=UNSET, alias="targetArn")
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    enabled: Optional[bool] = UNSET
    __pydantic_extra__: dict[str, AuditNotificationTarget] = Field(init=False)


class AuditNotificationTargetConfigurationsDict(TypedDict, extra_items=AuditNotificationTargetDict):  # type: ignore[call-arg, unused-ignore]
    target_arn: NotRequired[str]
    role_arn: NotRequired[str]
    enabled: NotRequired[bool]
