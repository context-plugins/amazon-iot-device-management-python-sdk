from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.thing_group_indexing_mode_thing_group_indexing_configuration import (
    ThingGroupIndexingModeThingGroupIndexingConfigurationOrStr,
)
from .field_model import FieldModel, FieldModelDict


class ThingGroupIndexingConfigurationIndexingConfigRequest(SdkBaseModel):
    """Thing group indexing configuration."""

    thing_group_indexing_mode: Optional[ThingGroupIndexingModeThingGroupIndexingConfigurationOrStr] = Field(
        default=UNSET, alias="thingGroupIndexingMode"
    )
    managed_fields: Optional[list[FieldModel]] = Field(default=UNSET, alias="managedFields")
    custom_fields: Optional[list[FieldModel]] = Field(default=UNSET, alias="customFields")


class ThingGroupIndexingConfigurationIndexingConfigRequestDict(TypedDict):
    thing_group_indexing_mode: NotRequired[ThingGroupIndexingModeThingGroupIndexingConfigurationOrStr]
    managed_fields: NotRequired[list[FieldModelDict]]
    custom_fields: NotRequired[list[FieldModelDict]]
