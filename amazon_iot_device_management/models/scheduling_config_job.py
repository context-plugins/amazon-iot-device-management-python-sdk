from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.job_end_behavior_scheduling_config import JobEndBehaviorSchedulingConfigOrStr
from .maintenance_window import MaintenanceWindow, MaintenanceWindowDict


class SchedulingConfigJob(SdkBaseModel):
    start_time: Optional[str] = Field(default=UNSET, alias="startTime")
    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    end_behavior: Optional[JobEndBehaviorSchedulingConfigOrStr] = Field(default=UNSET, alias="endBehavior")
    maintenance_windows: Optional[list[MaintenanceWindow]] = Field(default=UNSET, alias="maintenanceWindows")


class SchedulingConfigJobDict(TypedDict):
    start_time: NotRequired[str]
    end_time: NotRequired[str]
    end_behavior: NotRequired[JobEndBehaviorSchedulingConfigOrStr]
    maintenance_windows: NotRequired[list[MaintenanceWindowDict]]
