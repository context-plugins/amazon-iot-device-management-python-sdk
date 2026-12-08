from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregation_type_fleet_metric_request import (
    AggregationTypeFleetMetricRequest,
    AggregationTypeFleetMetricRequestDict,
)
from .enums.unit_fleet_metric_request import UnitFleetMetricRequestOrStr


class FleetMetricRequestUpdateFleetMetric(SdkBaseModel):
    query_string: Optional[str] = Field(default=UNSET, alias="queryString")
    """The search query string."""

    aggregation_type: Optional[AggregationTypeFleetMetricRequest] = Field(default=UNSET, alias="aggregationType")
    """The type of aggregation queries."""

    period: Optional[int] = UNSET
    """The time in seconds between fleet metric emissions. Range [60(1 min), 86400(1 day)] and must be multiple of
    60."""

    aggregation_field: Optional[str] = Field(default=UNSET, alias="aggregationField")
    """The field to aggregate."""

    description: Optional[str] = UNSET
    """The description of the fleet metric."""

    query_version: Optional[str] = Field(default=UNSET, alias="queryVersion")
    """The version of the query."""

    index_name: str = Field(alias="indexName")
    """The name of the index to search."""

    unit: Optional[UnitFleetMetricRequestOrStr] = UNSET
    """Used to support unit transformation such as milliseconds to seconds. The unit must be supported by <a
    href="https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_MetricDatum.html">CW metric</a>."""

    expected_version: Optional[int] = Field(default=UNSET, alias="expectedVersion")
    """The expected version of the fleet metric record in the registry."""


class FleetMetricRequestUpdateFleetMetricDict(TypedDict):
    query_string: NotRequired[str]
    aggregation_type: NotRequired[AggregationTypeFleetMetricRequestDict]
    period: NotRequired[int]
    aggregation_field: NotRequired[str]
    description: NotRequired[str]
    query_version: NotRequired[str]
    index_name: str
    unit: NotRequired[UnitFleetMetricRequestOrStr]
    expected_version: NotRequired[int]
