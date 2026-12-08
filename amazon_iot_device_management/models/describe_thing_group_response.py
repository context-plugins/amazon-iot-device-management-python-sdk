from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.dynamic_group_status_describe_thing_group_response import DynamicGroupStatusDescribeThingGroupResponseOrStr
from .thing_group_metadata_describe_thing_group_response import (
    ThingGroupMetadataDescribeThingGroupResponse,
    ThingGroupMetadataDescribeThingGroupResponseDict,
)
from .thing_group_properties_describe_thing_group_response import (
    ThingGroupPropertiesDescribeThingGroupResponse,
    ThingGroupPropertiesDescribeThingGroupResponseDict,
)


class DescribeThingGroupResponse(SdkBaseModel):
    thing_group_name: Optional[str] = Field(default=UNSET, alias="thingGroupName")
    thing_group_id: Optional[str] = Field(default=UNSET, alias="thingGroupId")
    thing_group_arn: Optional[str] = Field(default=UNSET, alias="thingGroupArn")
    version: Optional[int] = UNSET
    thing_group_properties: Optional[ThingGroupPropertiesDescribeThingGroupResponse] = Field(
        default=UNSET, alias="thingGroupProperties"
    )
    thing_group_metadata: Optional[ThingGroupMetadataDescribeThingGroupResponse] = Field(
        default=UNSET, alias="thingGroupMetadata"
    )
    index_name: Optional[str] = Field(default=UNSET, alias="indexName")
    query_string: Optional[str] = Field(default=UNSET, alias="queryString")
    query_version: Optional[str] = Field(default=UNSET, alias="queryVersion")
    status: Optional[DynamicGroupStatusDescribeThingGroupResponseOrStr] = UNSET


class DescribeThingGroupResponseDict(TypedDict):
    thing_group_name: NotRequired[str]
    thing_group_id: NotRequired[str]
    thing_group_arn: NotRequired[str]
    version: NotRequired[int]
    thing_group_properties: NotRequired[ThingGroupPropertiesDescribeThingGroupResponseDict]
    thing_group_metadata: NotRequired[ThingGroupMetadataDescribeThingGroupResponseDict]
    index_name: NotRequired[str]
    query_string: NotRequired[str]
    query_version: NotRequired[str]
    status: NotRequired[DynamicGroupStatusDescribeThingGroupResponseOrStr]
