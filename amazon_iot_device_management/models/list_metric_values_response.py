from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_datum import MetricDatum, MetricDatumDict


class ListMetricValuesResponse(SdkBaseModel):
    metric_datum_list: Optional[list[MetricDatum]] = Field(default=UNSET, alias="metricDatumList")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListMetricValuesResponseDict(TypedDict):
    metric_datum_list: NotRequired[list[MetricDatumDict]]
    next_token: NotRequired[str]
