from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_target_type_log_target import LogTargetTypeLogTargetOrStr


class LogTargetLogTargetConfiguration(SdkBaseModel):
    target_type: LogTargetTypeLogTargetOrStr = Field(alias="targetType")
    target_name: Optional[str] = Field(default=UNSET, alias="targetName")


class LogTargetLogTargetConfigurationDict(TypedDict):
    target_type: LogTargetTypeLogTargetOrStr
    target_name: NotRequired[str]
