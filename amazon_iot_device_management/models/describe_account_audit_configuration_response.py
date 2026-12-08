from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audit_check_configurations import AuditCheckConfigurations, AuditCheckConfigurationsDict
from .audit_notification_target_configurations import (
    AuditNotificationTargetConfigurations,
    AuditNotificationTargetConfigurationsDict,
)


class DescribeAccountAuditConfigurationResponse(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    audit_notification_target_configurations: Optional[AuditNotificationTargetConfigurations] = Field(
        default=UNSET, alias="auditNotificationTargetConfigurations"
    )
    audit_check_configurations: Optional[AuditCheckConfigurations] = Field(
        default=UNSET, alias="auditCheckConfigurations"
    )


class DescribeAccountAuditConfigurationResponseDict(TypedDict):
    role_arn: NotRequired[str]
    audit_notification_target_configurations: NotRequired[AuditNotificationTargetConfigurationsDict]
    audit_check_configurations: NotRequired[AuditCheckConfigurationsDict]
