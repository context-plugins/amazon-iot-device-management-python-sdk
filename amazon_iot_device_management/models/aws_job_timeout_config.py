from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AwsJobTimeoutConfig(SdkBaseModel):
    """Specifies the amount of time each device has to finish its execution of the job. A timer is started when the job
    execution status is set to <code>IN_PROGRESS</code>. If the job execution status is not set to another terminal
    state before the timer expires, it will be automatically set to <code>TIMED_OUT</code>."""

    in_progress_timeout_in_minutes: Optional[int] = Field(default=UNSET, alias="inProgressTimeoutInMinutes")


class AwsJobTimeoutConfigDict(TypedDict):
    in_progress_timeout_in_minutes: NotRequired[int]
