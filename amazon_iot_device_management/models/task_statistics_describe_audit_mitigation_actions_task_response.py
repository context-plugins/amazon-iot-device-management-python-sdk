from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkTypedExtrasModel
from .task_statistics_for_audit_check import TaskStatisticsForAuditCheck, TaskStatisticsForAuditCheckDict


class TaskStatisticsDescribeAuditMitigationActionsTaskResponse(SdkTypedExtrasModel):
    total_findings_count: Optional[int] = Field(default=UNSET, alias="totalFindingsCount")
    failed_findings_count: Optional[int] = Field(default=UNSET, alias="failedFindingsCount")
    succeeded_findings_count: Optional[int] = Field(default=UNSET, alias="succeededFindingsCount")
    skipped_findings_count: Optional[int] = Field(default=UNSET, alias="skippedFindingsCount")
    canceled_findings_count: Optional[int] = Field(default=UNSET, alias="canceledFindingsCount")
    __pydantic_extra__: dict[str, TaskStatisticsForAuditCheck] = Field(init=False)


class TaskStatisticsDescribeAuditMitigationActionsTaskResponseDict(  # type: ignore[call-arg, unused-ignore]
    TypedDict, extra_items=TaskStatisticsForAuditCheckDict
):
    total_findings_count: NotRequired[int]
    failed_findings_count: NotRequired[int]
    succeeded_findings_count: NotRequired[int]
    skipped_findings_count: NotRequired[int]
    canceled_findings_count: NotRequired[int]
