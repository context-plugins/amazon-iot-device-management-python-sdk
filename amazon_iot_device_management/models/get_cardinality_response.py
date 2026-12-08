from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetCardinalityResponse(SdkBaseModel):
    cardinality: Optional[int] = UNSET


class GetCardinalityResponseDict(TypedDict):
    cardinality: NotRequired[int]
