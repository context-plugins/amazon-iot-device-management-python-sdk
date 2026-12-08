from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .violation_event import ViolationEvent, ViolationEventDict


class ListViolationEventsResponse(SdkBaseModel):
    violation_events: Optional[list[ViolationEvent]] = Field(default=UNSET, alias="violationEvents")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListViolationEventsResponseDict(TypedDict):
    violation_events: NotRequired[list[ViolationEventDict]]
    next_token: NotRequired[str]
