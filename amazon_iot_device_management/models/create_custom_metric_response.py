from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateCustomMetricResponse(SdkBaseModel):
    metric_name: Optional[str] = Field(default=UNSET, alias="metricName")
    metric_arn: Optional[str] = Field(default=UNSET, alias="metricArn")


class CreateCustomMetricResponseDict(TypedDict):
    metric_name: NotRequired[str]
    metric_arn: NotRequired[str]
