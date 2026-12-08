from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .aggregation_type_describe_fleet_metric_response import (
    AggregationTypeDescribeFleetMetricResponse,
    AggregationTypeDescribeFleetMetricResponseDict,
)
from .enums.fleet_metric_unit_describe_fleet_metric_response import FleetMetricUnitDescribeFleetMetricResponseOrStr


class DescribeFleetMetricResponse(SdkBaseModel):
    metric_name: Optional[str] = Field(default=UNSET, alias="metricName")
    query_string: Optional[str] = Field(default=UNSET, alias="queryString")
    aggregation_type: Optional[AggregationTypeDescribeFleetMetricResponse] = Field(
        default=UNSET, alias="aggregationType"
    )
    period: Optional[int] = UNSET
    aggregation_field: Optional[str] = Field(default=UNSET, alias="aggregationField")
    description: Optional[str] = UNSET
    query_version: Optional[str] = Field(default=UNSET, alias="queryVersion")
    index_name: Optional[str] = Field(default=UNSET, alias="indexName")
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    unit: Optional[FleetMetricUnitDescribeFleetMetricResponseOrStr] = UNSET
    version: Optional[int] = UNSET
    metric_arn: Optional[str] = Field(default=UNSET, alias="metricArn")


class DescribeFleetMetricResponseDict(TypedDict):
    metric_name: NotRequired[str]
    query_string: NotRequired[str]
    aggregation_type: NotRequired[AggregationTypeDescribeFleetMetricResponseDict]
    period: NotRequired[int]
    aggregation_field: NotRequired[str]
    description: NotRequired[str]
    query_version: NotRequired[str]
    index_name: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
    unit: NotRequired[FleetMetricUnitDescribeFleetMetricResponseOrStr]
    version: NotRequired[int]
    metric_arn: NotRequired[str]
