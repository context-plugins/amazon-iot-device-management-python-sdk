from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.job_end_behavior_scheduling_config import JobEndBehaviorSchedulingConfigOrStr
from .maintenance_window import MaintenanceWindow, MaintenanceWindowDict


class SchedulingConfig(SdkBaseModel):
    """Specifies the date and time that a job will begin the rollout of the job document to all devices in the target
    group. Additionally, you can specify the end behavior for each job execution when it reaches the scheduled end
    time."""

    start_time: Optional[str] = Field(default=UNSET, alias="startTime")
    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    end_behavior: Optional[JobEndBehaviorSchedulingConfigOrStr] = Field(default=UNSET, alias="endBehavior")
    maintenance_windows: Optional[list[MaintenanceWindow]] = Field(default=UNSET, alias="maintenanceWindows")


class SchedulingConfigDict(TypedDict):
    start_time: NotRequired[str]
    end_time: NotRequired[str]
    end_behavior: NotRequired[JobEndBehaviorSchedulingConfigOrStr]
    maintenance_windows: NotRequired[list[MaintenanceWindowDict]]
