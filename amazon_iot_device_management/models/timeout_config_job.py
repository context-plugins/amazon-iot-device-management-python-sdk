from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TimeoutConfigJob(SdkBaseModel):
    in_progress_timeout_in_minutes: Optional[int] = Field(default=UNSET, alias="inProgressTimeoutInMinutes")


class TimeoutConfigJobDict(TypedDict):
    in_progress_timeout_in_minutes: NotRequired[int]
