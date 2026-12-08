from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .alert_targets import AlertTargets, AlertTargetsDict
from .behavior_aws_io_t_security_profiles_api import (
    BehaviorAwsIoTSecurityProfilesApi,
    BehaviorAwsIoTSecurityProfilesApiDict,
)
from .metric_to_retain import MetricToRetain, MetricToRetainDict


class DescribeSecurityProfileResponse(SdkBaseModel):
    security_profile_name: Optional[str] = Field(default=UNSET, alias="securityProfileName")
    security_profile_arn: Optional[str] = Field(default=UNSET, alias="securityProfileArn")
    security_profile_description: Optional[str] = Field(default=UNSET, alias="securityProfileDescription")
    behaviors: Optional[list[BehaviorAwsIoTSecurityProfilesApi]] = UNSET
    alert_targets: Optional[AlertTargets] = Field(default=UNSET, alias="alertTargets")
    additional_metrics_to_retain: Optional[list[str]] = Field(default=UNSET, alias="additionalMetricsToRetain")
    additional_metrics_to_retain_v2: Optional[list[MetricToRetain]] = Field(
        default=UNSET, alias="additionalMetricsToRetainV2"
    )
    version: Optional[int] = UNSET
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")


class DescribeSecurityProfileResponseDict(TypedDict):
    security_profile_name: NotRequired[str]
    security_profile_arn: NotRequired[str]
    security_profile_description: NotRequired[str]
    behaviors: NotRequired[list[BehaviorAwsIoTSecurityProfilesApiDict]]
    alert_targets: NotRequired[AlertTargetsDict]
    additional_metrics_to_retain: NotRequired[list[str]]
    additional_metrics_to_retain_v2: NotRequired[list[MetricToRetainDict]]
    version: NotRequired[int]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
