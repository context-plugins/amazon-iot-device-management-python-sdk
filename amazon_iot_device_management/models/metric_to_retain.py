from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_dimension_variant_phuoto import MetricDimensionVariantPhuoto, MetricDimensionVariantPhuotoDict


class MetricToRetain(SdkBaseModel):
    """The metric you want to retain. Dimensions are optional."""

    metric: str
    metric_dimension: Optional[MetricDimensionVariantPhuoto] = Field(default=UNSET, alias="metricDimension")


class MetricToRetainDict(TypedDict):
    metric: str
    metric_dimension: NotRequired[MetricDimensionVariantPhuotoDict]
