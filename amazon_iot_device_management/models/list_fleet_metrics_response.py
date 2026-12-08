from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fleet_metric_name_and_arn import FleetMetricNameAndArn, FleetMetricNameAndArnDict


class ListFleetMetricsResponse(SdkBaseModel):
    fleet_metrics: Optional[list[FleetMetricNameAndArn]] = Field(default=UNSET, alias="fleetMetrics")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListFleetMetricsResponseDict(TypedDict):
    fleet_metrics: NotRequired[list[FleetMetricNameAndArnDict]]
    next_token: NotRequired[str]
