from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .thing_group_indexing_configuration_indexing_config_request import (
    ThingGroupIndexingConfigurationIndexingConfigRequest,
    ThingGroupIndexingConfigurationIndexingConfigRequestDict,
)
from .thing_indexing_configuration_indexing_config_request import (
    ThingIndexingConfigurationIndexingConfigRequest,
    ThingIndexingConfigurationIndexingConfigRequestDict,
)


class IndexingConfigRequest(SdkBaseModel):
    thing_indexing_configuration: Optional[ThingIndexingConfigurationIndexingConfigRequest] = Field(
        default=UNSET, alias="thingIndexingConfiguration"
    )
    """The thing indexing configuration. For more information, see <a
    href="https://docs.aws.amazon.com/iot/latest/developerguide/managing-index.html">Managing Thing Indexing</a>."""

    thing_group_indexing_configuration: Optional[ThingGroupIndexingConfigurationIndexingConfigRequest] = Field(
        default=UNSET, alias="thingGroupIndexingConfiguration"
    )
    """Thing group indexing configuration."""


class IndexingConfigRequestDict(TypedDict):
    thing_indexing_configuration: NotRequired[ThingIndexingConfigurationIndexingConfigRequestDict]
    thing_group_indexing_configuration: NotRequired[ThingGroupIndexingConfigurationIndexingConfigRequestDict]
