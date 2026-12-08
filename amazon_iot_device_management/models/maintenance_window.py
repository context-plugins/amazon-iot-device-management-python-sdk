from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MaintenanceWindow(SdkBaseModel):
    """An optional configuration within the <code>SchedulingConfig</code> to setup a recurring maintenance window with a
    predetermined start time and duration for the rollout of a job document to all devices in a target group for a
    job."""

    start_time: str = Field(alias="startTime")
    duration_in_minutes: int = Field(alias="durationInMinutes")


class MaintenanceWindowDict(TypedDict):
    start_time: str
    duration_in_minutes: int
