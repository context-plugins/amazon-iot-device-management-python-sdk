from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.audit_finding_severity_audit_finding import AuditFindingSeverityAuditFindingOrStr
from .non_compliant_resource_audit_finding import NonCompliantResourceAuditFinding, NonCompliantResourceAuditFindingDict
from .related_resource import RelatedResource, RelatedResourceDict


class AuditFinding(SdkBaseModel):
    """The findings (results) of the audit."""

    finding_id: Optional[str] = Field(default=UNSET, alias="findingId")
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    check_name: Optional[str] = Field(default=UNSET, alias="checkName")
    task_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="taskStartTime")
    finding_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="findingTime")
    severity: Optional[AuditFindingSeverityAuditFindingOrStr] = UNSET
    non_compliant_resource: Optional[NonCompliantResourceAuditFinding] = Field(
        default=UNSET, alias="nonCompliantResource"
    )
    related_resources: Optional[list[RelatedResource]] = Field(default=UNSET, alias="relatedResources")
    reason_for_non_compliance: Optional[str] = Field(default=UNSET, alias="reasonForNonCompliance")
    reason_for_non_compliance_code: Optional[str] = Field(default=UNSET, alias="reasonForNonComplianceCode")
    is_suppressed: Optional[bool] = Field(default=UNSET, alias="isSuppressed")


class AuditFindingDict(TypedDict):
    finding_id: NotRequired[str]
    task_id: NotRequired[str]
    check_name: NotRequired[str]
    task_start_time: NotRequired[RFC3339DateTime]
    finding_time: NotRequired[RFC3339DateTime]
    severity: NotRequired[AuditFindingSeverityAuditFindingOrStr]
    non_compliant_resource: NotRequired[NonCompliantResourceAuditFindingDict]
    related_resources: NotRequired[list[RelatedResourceDict]]
    reason_for_non_compliance: NotRequired[str]
    reason_for_non_compliance_code: NotRequired[str]
    is_suppressed: NotRequired[bool]
