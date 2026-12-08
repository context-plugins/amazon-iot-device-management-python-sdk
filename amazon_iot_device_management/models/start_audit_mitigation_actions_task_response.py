from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartAuditMitigationActionsTaskResponse(SdkBaseModel):
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")


class StartAuditMitigationActionsTaskResponseDict(TypedDict):
    task_id: NotRequired[str]
