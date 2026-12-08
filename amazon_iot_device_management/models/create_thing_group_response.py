from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateThingGroupResponse(SdkBaseModel):
    thing_group_name: Optional[str] = Field(default=UNSET, alias="thingGroupName")
    thing_group_arn: Optional[str] = Field(default=UNSET, alias="thingGroupArn")
    thing_group_id: Optional[str] = Field(default=UNSET, alias="thingGroupId")


class CreateThingGroupResponseDict(TypedDict):
    thing_group_name: NotRequired[str]
    thing_group_arn: NotRequired[str]
    thing_group_id: NotRequired[str]
