from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DetectMitigationActionsTaskStatistics(SdkBaseModel):
    """The statistics of a mitigation action task."""

    actions_executed: Optional[int] = Field(default=UNSET, alias="actionsExecuted")
    actions_skipped: Optional[int] = Field(default=UNSET, alias="actionsSkipped")
    actions_failed: Optional[int] = Field(default=UNSET, alias="actionsFailed")


class DetectMitigationActionsTaskStatisticsDict(TypedDict):
    actions_executed: NotRequired[int]
    actions_skipped: NotRequired[int]
    actions_failed: NotRequired[int]
