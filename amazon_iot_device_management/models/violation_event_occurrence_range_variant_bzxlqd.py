from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class ViolationEventOccurrenceRangeVariantBzxlqd(SdkBaseModel):
    start_time: RFC3339DateTime = Field(alias="startTime")
    end_time: RFC3339DateTime = Field(alias="endTime")


class ViolationEventOccurrenceRangeVariantBzxlqdDict(TypedDict):
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
