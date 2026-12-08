from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .value import Value, ValueDict


class MetricDatum(SdkBaseModel):
    """A metric."""

    timestamp: Optional[RFC3339DateTime] = UNSET
    value: Optional[Value] = UNSET


class MetricDatumDict(TypedDict):
    timestamp: NotRequired[RFC3339DateTime]
    value: NotRequired[ValueDict]
