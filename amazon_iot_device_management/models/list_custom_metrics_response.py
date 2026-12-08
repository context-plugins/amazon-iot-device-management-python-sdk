from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListCustomMetricsResponse(SdkBaseModel):
    metric_names: Optional[list[str]] = Field(default=UNSET, alias="metricNames")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListCustomMetricsResponseDict(TypedDict):
    metric_names: NotRequired[list[str]]
    next_token: NotRequired[str]
