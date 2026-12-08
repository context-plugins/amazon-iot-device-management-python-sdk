from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.aggregation_type_name_aggregation_type import AggregationTypeNameAggregationTypeOrStr


class AggregationTypeDescribeFleetMetricResponse(SdkBaseModel):
    name: AggregationTypeNameAggregationTypeOrStr
    values: Optional[list[str]] = UNSET


class AggregationTypeDescribeFleetMetricResponseDict(TypedDict):
    name: AggregationTypeNameAggregationTypeOrStr
    values: NotRequired[list[str]]
