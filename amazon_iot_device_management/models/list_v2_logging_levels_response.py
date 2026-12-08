from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .log_target_configuration import LogTargetConfiguration, LogTargetConfigurationDict


class ListV2LoggingLevelsResponse(SdkBaseModel):
    log_target_configurations: Optional[list[LogTargetConfiguration]] = Field(
        default=UNSET, alias="logTargetConfigurations"
    )
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListV2LoggingLevelsResponseDict(TypedDict):
    log_target_configurations: NotRequired[list[LogTargetConfigurationDict]]
    next_token: NotRequired[str]
