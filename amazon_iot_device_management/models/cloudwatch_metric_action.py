from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CloudwatchMetricAction(SdkBaseModel):
    """Describes an action that captures a CloudWatch metric."""

    role_arn: str = Field(alias="roleArn")
    metric_namespace: str = Field(alias="metricNamespace")
    metric_name: str = Field(alias="metricName")
    metric_value: str = Field(alias="metricValue")
    metric_unit: str = Field(alias="metricUnit")
    metric_timestamp: Optional[str] = Field(default=UNSET, alias="metricTimestamp")


class CloudwatchMetricActionDict(TypedDict):
    role_arn: str
    metric_namespace: str
    metric_name: str
    metric_value: str
    metric_unit: str
    metric_timestamp: NotRequired[str]
