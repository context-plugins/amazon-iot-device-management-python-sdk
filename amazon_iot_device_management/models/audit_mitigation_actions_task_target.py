from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audit_check_to_reason_code_filter import AuditCheckToReasonCodeFilter, AuditCheckToReasonCodeFilterDict


class AuditMitigationActionsTaskTarget(SdkBaseModel):
    """Used in MitigationActionParams, this information identifies the target findings to which the mitigation actions
    are applied. Only one entry appears."""

    audit_task_id: Optional[str] = Field(default=UNSET, alias="auditTaskId")
    finding_ids: Optional[list[str]] = Field(default=UNSET, alias="findingIds")
    audit_check_to_reason_code_filter: Optional[AuditCheckToReasonCodeFilter] = Field(
        default=UNSET, alias="auditCheckToReasonCodeFilter"
    )


class AuditMitigationActionsTaskTargetDict(TypedDict):
    audit_task_id: NotRequired[str]
    finding_ids: NotRequired[list[str]]
    audit_check_to_reason_code_filter: NotRequired[AuditCheckToReasonCodeFilterDict]
