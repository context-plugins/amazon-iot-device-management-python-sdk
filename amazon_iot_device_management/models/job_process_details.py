from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JobProcessDetails(SdkBaseModel):
    """The job process details."""

    processing_targets: Optional[list[str]] = Field(default=UNSET, alias="processingTargets")
    number_of_canceled_things: Optional[int] = Field(default=UNSET, alias="numberOfCanceledThings")
    number_of_succeeded_things: Optional[int] = Field(default=UNSET, alias="numberOfSucceededThings")
    number_of_failed_things: Optional[int] = Field(default=UNSET, alias="numberOfFailedThings")
    number_of_rejected_things: Optional[int] = Field(default=UNSET, alias="numberOfRejectedThings")
    number_of_queued_things: Optional[int] = Field(default=UNSET, alias="numberOfQueuedThings")
    number_of_in_progress_things: Optional[int] = Field(default=UNSET, alias="numberOfInProgressThings")
    number_of_removed_things: Optional[int] = Field(default=UNSET, alias="numberOfRemovedThings")
    number_of_timed_out_things: Optional[int] = Field(default=UNSET, alias="numberOfTimedOutThings")


class JobProcessDetailsDict(TypedDict):
    processing_targets: NotRequired[list[str]]
    number_of_canceled_things: NotRequired[int]
    number_of_succeeded_things: NotRequired[int]
    number_of_failed_things: NotRequired[int]
    number_of_rejected_things: NotRequired[int]
    number_of_queued_things: NotRequired[int]
    number_of_in_progress_things: NotRequired[int]
    number_of_removed_things: NotRequired[int]
    number_of_timed_out_things: NotRequired[int]
