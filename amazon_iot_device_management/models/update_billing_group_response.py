from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateBillingGroupResponse(SdkBaseModel):
    version: Optional[int] = UNSET


class UpdateBillingGroupResponseDict(TypedDict):
    version: NotRequired[int]
