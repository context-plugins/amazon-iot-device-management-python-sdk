from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.device_defender_indexing_mode_thing_indexing_configuration import (
    DeviceDefenderIndexingModeThingIndexingConfigurationOrStr,
)
from .enums.named_shadow_indexing_mode_thing_indexing_configuration import (
    NamedShadowIndexingModeThingIndexingConfigurationOrStr,
)
from .enums.thing_connectivity_indexing_mode_thing_indexing_configuration import (
    ThingConnectivityIndexingModeThingIndexingConfigurationOrStr,
)
from .enums.thing_indexing_mode_thing_indexing_configuration import ThingIndexingModeThingIndexingConfigurationOrStr
from .field_model import FieldModel, FieldModelDict
from .filter import Filter, FilterDict


class ThingIndexingConfigurationIndexingConfigRequest(SdkBaseModel):
    """The thing indexing configuration. For more information, see <a
    href="https://docs.aws.amazon.com/iot/latest/developerguide/managing-index.html">Managing Thing Indexing</a>."""

    thing_indexing_mode: Optional[ThingIndexingModeThingIndexingConfigurationOrStr] = Field(
        default=UNSET, alias="thingIndexingMode"
    )
    thing_connectivity_indexing_mode: Optional[ThingConnectivityIndexingModeThingIndexingConfigurationOrStr] = Field(
        default=UNSET, alias="thingConnectivityIndexingMode"
    )
    device_defender_indexing_mode: Optional[DeviceDefenderIndexingModeThingIndexingConfigurationOrStr] = Field(
        default=UNSET, alias="deviceDefenderIndexingMode"
    )
    named_shadow_indexing_mode: Optional[NamedShadowIndexingModeThingIndexingConfigurationOrStr] = Field(
        default=UNSET, alias="namedShadowIndexingMode"
    )
    managed_fields: Optional[list[FieldModel]] = Field(default=UNSET, alias="managedFields")
    custom_fields: Optional[list[FieldModel]] = Field(default=UNSET, alias="customFields")
    filter: Optional[Filter] = UNSET


class ThingIndexingConfigurationIndexingConfigRequestDict(TypedDict):
    thing_indexing_mode: NotRequired[ThingIndexingModeThingIndexingConfigurationOrStr]
    thing_connectivity_indexing_mode: NotRequired[ThingConnectivityIndexingModeThingIndexingConfigurationOrStr]
    device_defender_indexing_mode: NotRequired[DeviceDefenderIndexingModeThingIndexingConfigurationOrStr]
    named_shadow_indexing_mode: NotRequired[NamedShadowIndexingModeThingIndexingConfigurationOrStr]
    managed_fields: NotRequired[list[FieldModelDict]]
    custom_fields: NotRequired[list[FieldModelDict]]
    filter: NotRequired[FilterDict]
