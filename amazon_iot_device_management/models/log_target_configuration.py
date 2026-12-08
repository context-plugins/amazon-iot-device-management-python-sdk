from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_level_log_target_configuration import LogLevelLogTargetConfigurationOrStr
from .log_target_log_target_configuration import LogTargetLogTargetConfiguration, LogTargetLogTargetConfigurationDict


class LogTargetConfiguration(SdkBaseModel):
    """The target configuration."""

    log_target: Optional[LogTargetLogTargetConfiguration] = Field(default=UNSET, alias="logTarget")
    log_level: Optional[LogLevelLogTargetConfigurationOrStr] = Field(default=UNSET, alias="logLevel")


class LogTargetConfigurationDict(TypedDict):
    log_target: NotRequired[LogTargetLogTargetConfigurationDict]
    log_level: NotRequired[LogLevelLogTargetConfigurationOrStr]
