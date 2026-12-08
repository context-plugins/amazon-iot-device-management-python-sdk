from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .group_name_and_arn import GroupNameAndArn, GroupNameAndArnDict


class ThingGroupMetadataDescribeThingGroupResponse(SdkBaseModel):
    parent_group_name: Optional[str] = Field(default=UNSET, alias="parentGroupName")
    root_to_parent_thing_groups: Optional[list[GroupNameAndArn]] = Field(default=UNSET, alias="rootToParentThingGroups")
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")


class ThingGroupMetadataDescribeThingGroupResponseDict(TypedDict):
    parent_group_name: NotRequired[str]
    root_to_parent_thing_groups: NotRequired[list[GroupNameAndArnDict]]
    creation_date: NotRequired[RFC3339DateTime]
