from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PercentPair(SdkBaseModel):
    """Describes the percentile and percentile value."""

    percent: Optional[float] = UNSET
    value: Optional[float] = UNSET


class PercentPairDict(TypedDict):
    percent: NotRequired[float]
    value: NotRequired[float]
