from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScheduledJobRollout(SdkBaseModel):
    """Displays the next seven maintenance window occurrences and their start times."""

    start_time: Optional[str] = Field(default=UNSET, alias="startTime")


class ScheduledJobRolloutDict(TypedDict):
    start_time: NotRequired[str]
