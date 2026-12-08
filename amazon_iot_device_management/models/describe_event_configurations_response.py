from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .event_configurations import EventConfigurations, EventConfigurationsDict


class DescribeEventConfigurationsResponse(SdkBaseModel):
    event_configurations: Optional[EventConfigurations] = Field(default=UNSET, alias="eventConfigurations")
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")


class DescribeEventConfigurationsResponseDict(TypedDict):
    event_configurations: NotRequired[EventConfigurationsDict]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
