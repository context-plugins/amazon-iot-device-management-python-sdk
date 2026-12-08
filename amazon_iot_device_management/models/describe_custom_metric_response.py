from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.custom_metric_type_variant_oqswtb import CustomMetricTypeVariantOqswtbOrStr


class DescribeCustomMetricResponse(SdkBaseModel):
    metric_name: Optional[str] = Field(default=UNSET, alias="metricName")
    metric_arn: Optional[str] = Field(default=UNSET, alias="metricArn")
    metric_type: Optional[CustomMetricTypeVariantOqswtbOrStr] = Field(default=UNSET, alias="metricType")
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")


class DescribeCustomMetricResponseDict(TypedDict):
    metric_name: NotRequired[str]
    metric_arn: NotRequired[str]
    metric_type: NotRequired[CustomMetricTypeVariantOqswtbOrStr]
    display_name: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
