from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateDynamicThingGroupResponse(SdkBaseModel):
    version: Optional[int] = UNSET


class UpdateDynamicThingGroupResponseDict(TypedDict):
    version: NotRequired[int]
