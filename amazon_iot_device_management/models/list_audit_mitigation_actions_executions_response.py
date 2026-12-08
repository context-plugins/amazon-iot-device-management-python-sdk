from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audit_mitigation_action_execution_metadata import (
    AuditMitigationActionExecutionMetadata,
    AuditMitigationActionExecutionMetadataDict,
)


class ListAuditMitigationActionsExecutionsResponse(SdkBaseModel):
    actions_executions: Optional[list[AuditMitigationActionExecutionMetadata]] = Field(
        default=UNSET, alias="actionsExecutions"
    )
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListAuditMitigationActionsExecutionsResponseDict(TypedDict):
    actions_executions: NotRequired[list[AuditMitigationActionExecutionMetadataDict]]
    next_token: NotRequired[str]
