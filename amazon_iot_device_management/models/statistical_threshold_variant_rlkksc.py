from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StatisticalThresholdVariantRlkksc(SdkBaseModel):
    statistic: Optional[str] = UNSET


class StatisticalThresholdVariantRlkkscDict(TypedDict):
    statistic: NotRequired[str]
