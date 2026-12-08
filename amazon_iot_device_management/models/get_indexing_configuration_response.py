from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .thing_group_indexing_configuration_get_indexing_configuration_response import (
    ThingGroupIndexingConfigurationGetIndexingConfigurationResponse,
    ThingGroupIndexingConfigurationGetIndexingConfigurationResponseDict,
)
from .thing_indexing_configuration_get_indexing_configuration_response import (
    ThingIndexingConfigurationGetIndexingConfigurationResponse,
    ThingIndexingConfigurationGetIndexingConfigurationResponseDict,
)


class GetIndexingConfigurationResponse(SdkBaseModel):
    thing_indexing_configuration: Optional[ThingIndexingConfigurationGetIndexingConfigurationResponse] = Field(
        default=UNSET, alias="thingIndexingConfiguration"
    )
    thing_group_indexing_configuration: Optional[
        ThingGroupIndexingConfigurationGetIndexingConfigurationResponse
    ] = Field(default=UNSET, alias="thingGroupIndexingConfiguration")


class GetIndexingConfigurationResponseDict(TypedDict):
    thing_indexing_configuration: NotRequired[ThingIndexingConfigurationGetIndexingConfigurationResponseDict]
    thing_group_indexing_configuration: NotRequired[ThingGroupIndexingConfigurationGetIndexingConfigurationResponseDict]
