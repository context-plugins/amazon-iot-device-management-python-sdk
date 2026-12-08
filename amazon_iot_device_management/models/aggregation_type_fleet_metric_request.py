from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.aggregation_type_name_aggregation_type import AggregationTypeNameAggregationTypeOrStr


class AggregationTypeFleetMetricRequest(SdkBaseModel):
    """The type of aggregation queries."""

    name: Optional[AggregationTypeNameAggregationTypeOrStr] = UNSET
    values: Optional[list[str]] = UNSET


class AggregationTypeFleetMetricRequestDict(TypedDict):
    name: NotRequired[AggregationTypeNameAggregationTypeOrStr]
    values: NotRequired[list[str]]
