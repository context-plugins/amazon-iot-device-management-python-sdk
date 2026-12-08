from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.thing_group_indexing_mode_thing_group_indexing_configuration import (
    ThingGroupIndexingModeThingGroupIndexingConfigurationOrStr,
)
from .field_model import FieldModel, FieldModelDict


class ThingGroupIndexingConfigurationGetIndexingConfigurationResponse(SdkBaseModel):
    thing_group_indexing_mode: ThingGroupIndexingModeThingGroupIndexingConfigurationOrStr = Field(
        alias="thingGroupIndexingMode"
    )
    managed_fields: Optional[list[FieldModel]] = Field(default=UNSET, alias="managedFields")
    custom_fields: Optional[list[FieldModel]] = Field(default=UNSET, alias="customFields")


class ThingGroupIndexingConfigurationGetIndexingConfigurationResponseDict(TypedDict):
    thing_group_indexing_mode: ThingGroupIndexingModeThingGroupIndexingConfigurationOrStr
    managed_fields: NotRequired[list[FieldModelDict]]
    custom_fields: NotRequired[list[FieldModelDict]]
