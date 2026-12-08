from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateDynamicThingGroupResponse(SdkBaseModel):
    thing_group_name: Optional[str] = Field(default=UNSET, alias="thingGroupName")
    thing_group_arn: Optional[str] = Field(default=UNSET, alias="thingGroupArn")
    thing_group_id: Optional[str] = Field(default=UNSET, alias="thingGroupId")
    index_name: Optional[str] = Field(default=UNSET, alias="indexName")
    query_string: Optional[str] = Field(default=UNSET, alias="queryString")
    query_version: Optional[str] = Field(default=UNSET, alias="queryVersion")


class CreateDynamicThingGroupResponseDict(TypedDict):
    thing_group_name: NotRequired[str]
    thing_group_arn: NotRequired[str]
    thing_group_id: NotRequired[str]
    index_name: NotRequired[str]
    query_string: NotRequired[str]
    query_version: NotRequired[str]
