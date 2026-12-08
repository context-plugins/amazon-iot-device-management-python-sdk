from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TaskStatisticsForAuditCheck(SdkBaseModel):
    """Provides summary counts of how many tasks for findings are in a particular state. This information is included in
    the response from DescribeAuditMitigationActionsTask."""

    total_findings_count: Optional[int] = Field(default=UNSET, alias="totalFindingsCount")
    failed_findings_count: Optional[int] = Field(default=UNSET, alias="failedFindingsCount")
    succeeded_findings_count: Optional[int] = Field(default=UNSET, alias="succeededFindingsCount")
    skipped_findings_count: Optional[int] = Field(default=UNSET, alias="skippedFindingsCount")
    canceled_findings_count: Optional[int] = Field(default=UNSET, alias="canceledFindingsCount")


class TaskStatisticsForAuditCheckDict(TypedDict):
    total_findings_count: NotRequired[int]
    failed_findings_count: NotRequired[int]
    succeeded_findings_count: NotRequired[int]
    skipped_findings_count: NotRequired[int]
    canceled_findings_count: NotRequired[int]
