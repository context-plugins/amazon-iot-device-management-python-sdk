from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.abort_action_abort_criteria import AbortActionAbortCriteriaOrStr
from .enums.job_execution_failure_type_abort_criteria import JobExecutionFailureTypeAbortCriteriaOrStr


class AbortCriteria(SdkBaseModel):
    """The criteria that determine when and how a job abort takes place."""

    failure_type: JobExecutionFailureTypeAbortCriteriaOrStr = Field(alias="failureType")
    action: AbortActionAbortCriteriaOrStr
    threshold_percentage: float = Field(alias="thresholdPercentage")
    min_number_of_executed_things: int = Field(alias="minNumberOfExecutedThings")


class AbortCriteriaDict(TypedDict):
    failure_type: JobExecutionFailureTypeAbortCriteriaOrStr
    action: AbortActionAbortCriteriaOrStr
    threshold_percentage: float
    min_number_of_executed_things: int
