from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audit_finding import AuditFinding, AuditFindingDict


class ListAuditFindingsResponse(SdkBaseModel):
    findings: Optional[list[AuditFinding]] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListAuditFindingsResponseDict(TypedDict):
    findings: NotRequired[list[AuditFindingDict]]
    next_token: NotRequired[str]
