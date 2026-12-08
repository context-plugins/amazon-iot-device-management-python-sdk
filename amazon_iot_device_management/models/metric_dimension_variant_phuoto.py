from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.dimension_value_operator_metric_dimension import DimensionValueOperatorMetricDimensionOrStr


class MetricDimensionVariantPhuoto(SdkBaseModel):
    dimension_name: str = Field(alias="dimensionName")
    operator: Optional[DimensionValueOperatorMetricDimensionOrStr] = UNSET


class MetricDimensionVariantPhuotoDict(TypedDict):
    dimension_name: str
    operator: NotRequired[DimensionValueOperatorMetricDimensionOrStr]
