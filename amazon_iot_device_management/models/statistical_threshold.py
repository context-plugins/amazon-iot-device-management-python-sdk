from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StatisticalThreshold(SdkBaseModel):
    """A statistical ranking (percentile) that indicates a threshold value by which a behavior is determined to be in
    compliance or in violation of the behavior."""

    statistic: Optional[str] = UNSET


class StatisticalThresholdDict(TypedDict):
    statistic: NotRequired[str]
