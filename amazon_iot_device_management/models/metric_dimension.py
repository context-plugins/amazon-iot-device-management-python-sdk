from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.dimension_value_operator_metric_dimension import DimensionValueOperatorMetricDimensionOrStr


class MetricDimension(SdkBaseModel):
    """The dimension of a metric."""

    dimension_name: str = Field(alias="dimensionName")
    operator: Optional[DimensionValueOperatorMetricDimensionOrStr] = UNSET


class MetricDimensionDict(TypedDict):
    dimension_name: str
    operator: NotRequired[DimensionValueOperatorMetricDimensionOrStr]
