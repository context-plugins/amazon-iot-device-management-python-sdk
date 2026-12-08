from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TaskStatistics(SdkBaseModel):
    """Statistics for the checks performed during the audit."""

    total_checks: Optional[int] = Field(default=UNSET, alias="totalChecks")
    in_progress_checks: Optional[int] = Field(default=UNSET, alias="inProgressChecks")
    waiting_for_data_collection_checks: Optional[int] = Field(default=UNSET, alias="waitingForDataCollectionChecks")
    compliant_checks: Optional[int] = Field(default=UNSET, alias="compliantChecks")
    non_compliant_checks: Optional[int] = Field(default=UNSET, alias="nonCompliantChecks")
    failed_checks: Optional[int] = Field(default=UNSET, alias="failedChecks")
    canceled_checks: Optional[int] = Field(default=UNSET, alias="canceledChecks")


class TaskStatisticsDict(TypedDict):
    total_checks: NotRequired[int]
    in_progress_checks: NotRequired[int]
    waiting_for_data_collection_checks: NotRequired[int]
    compliant_checks: NotRequired[int]
    non_compliant_checks: NotRequired[int]
    failed_checks: NotRequired[int]
    canceled_checks: NotRequired[int]
