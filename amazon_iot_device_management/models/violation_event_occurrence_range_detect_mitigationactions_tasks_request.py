from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ViolationEventOccurrenceRangeDetectMitigationactionsTasksRequest(SdkBaseModel):
    """Specifies the time period of which violation events occurred between."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")


class ViolationEventOccurrenceRangeDetectMitigationactionsTasksRequestDict(TypedDict):
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
