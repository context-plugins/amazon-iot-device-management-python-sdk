from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .active_violation import ActiveViolation, ActiveViolationDict


class ListActiveViolationsResponse(SdkBaseModel):
    active_violations: Optional[list[ActiveViolation]] = Field(default=UNSET, alias="activeViolations")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListActiveViolationsResponseDict(TypedDict):
    active_violations: NotRequired[list[ActiveViolationDict]]
    next_token: NotRequired[str]
