from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateDimensionResponse(SdkBaseModel):
    name: Optional[str] = UNSET
    arn: Optional[str] = UNSET


class CreateDimensionResponseDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
