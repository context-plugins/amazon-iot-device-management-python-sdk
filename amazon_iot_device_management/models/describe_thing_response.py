from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attributes import Attributes, AttributesDict


class DescribeThingResponse(SdkBaseModel):
    """The output from the DescribeThing operation."""

    default_client_id: Optional[str] = Field(default=UNSET, alias="defaultClientId")
    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    thing_id: Optional[str] = Field(default=UNSET, alias="thingId")
    thing_arn: Optional[str] = Field(default=UNSET, alias="thingArn")
    thing_type_name: Optional[str] = Field(default=UNSET, alias="thingTypeName")
    attributes: Optional[Attributes] = UNSET
    version: Optional[int] = UNSET
    billing_group_name: Optional[str] = Field(default=UNSET, alias="billingGroupName")


class DescribeThingResponseDict(TypedDict):
    default_client_id: NotRequired[str]
    thing_name: NotRequired[str]
    thing_id: NotRequired[str]
    thing_arn: NotRequired[str]
    thing_type_name: NotRequired[str]
    attributes: NotRequired[AttributesDict]
    version: NotRequired[int]
    billing_group_name: NotRequired[str]
