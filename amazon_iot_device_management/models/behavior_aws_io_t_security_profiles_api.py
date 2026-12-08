from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .criteria import Criteria, CriteriaDict
from .metric_dimension_variant_phuoto import MetricDimensionVariantPhuoto, MetricDimensionVariantPhuotoDict


class BehaviorAwsIoTSecurityProfilesApi(SdkBaseModel):
    """A Device Defender security profile behavior."""

    name: str
    metric: Optional[str] = UNSET
    metric_dimension: Optional[MetricDimensionVariantPhuoto] = Field(default=UNSET, alias="metricDimension")
    criteria: Optional[Criteria] = UNSET
    suppress_alerts: Optional[bool] = Field(default=UNSET, alias="suppressAlerts")


class BehaviorAwsIoTSecurityProfilesApiDict(TypedDict):
    name: str
    metric: NotRequired[str]
    metric_dimension: NotRequired[MetricDimensionVariantPhuotoDict]
    criteria: NotRequired[CriteriaDict]
    suppress_alerts: NotRequired[bool]
