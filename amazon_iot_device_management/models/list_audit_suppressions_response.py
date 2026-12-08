from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audit_suppression import AuditSuppression, AuditSuppressionDict


class ListAuditSuppressionsResponse(SdkBaseModel):
    suppressions: Optional[list[AuditSuppression]] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListAuditSuppressionsResponseDict(TypedDict):
    suppressions: NotRequired[list[AuditSuppressionDict]]
    next_token: NotRequired[str]
