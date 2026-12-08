from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_name_and_arn import GroupNameAndArn, GroupNameAndArnDict


class ListThingGroupsForThingResponse(SdkBaseModel):
    thing_groups: Optional[list[GroupNameAndArn]] = Field(default=UNSET, alias="thingGroups")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListThingGroupsForThingResponseDict(TypedDict):
    thing_groups: NotRequired[list[GroupNameAndArnDict]]
    next_token: NotRequired[str]
