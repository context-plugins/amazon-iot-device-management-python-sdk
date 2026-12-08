from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_target_type_log_target import LogTargetTypeLogTargetOrStr


class LogTargetV2LoggingLevelRequest(SdkBaseModel):
    """A log target."""

    target_type: Optional[LogTargetTypeLogTargetOrStr] = Field(default=UNSET, alias="targetType")
    target_name: Optional[str] = Field(default=UNSET, alias="targetName")


class LogTargetV2LoggingLevelRequestDict(TypedDict):
    target_type: NotRequired[LogTargetTypeLogTargetOrStr]
    target_name: NotRequired[str]
