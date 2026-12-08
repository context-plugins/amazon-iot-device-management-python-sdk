from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetricValue(SdkBaseModel):
    """The value to be compared with the <code>metric</code>."""

    count: Optional[int] = UNSET
    cidrs: Optional[list[str]] = UNSET
    ports: Optional[list[int]] = UNSET
    number: Optional[float] = UNSET
    numbers: Optional[list[float]] = UNSET
    strings: Optional[list[str]] = UNSET


class MetricValueDict(TypedDict):
    count: NotRequired[int]
    cidrs: NotRequired[list[str]]
    ports: NotRequired[list[int]]
    number: NotRequired[float]
    numbers: NotRequired[list[float]]
    strings: NotRequired[list[str]]
