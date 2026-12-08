from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.aws_job_abort_criteria_abort_action_aws_job_abort_criteria import (
    AwsJobAbortCriteriaAbortActionAwsJobAbortCriteriaOrStr,
)
from .enums.aws_job_abort_criteria_failure_type_aws_job_abort_criteria import (
    AwsJobAbortCriteriaFailureTypeAwsJobAbortCriteriaOrStr,
)


class AwsJobAbortCriteria(SdkBaseModel):
    """The criteria that determine when and how a job abort takes place."""

    failure_type: AwsJobAbortCriteriaFailureTypeAwsJobAbortCriteriaOrStr = Field(alias="failureType")
    action: AwsJobAbortCriteriaAbortActionAwsJobAbortCriteriaOrStr
    threshold_percentage: float = Field(alias="thresholdPercentage")
    min_number_of_executed_things: int = Field(alias="minNumberOfExecutedThings")


class AwsJobAbortCriteriaDict(TypedDict):
    failure_type: AwsJobAbortCriteriaFailureTypeAwsJobAbortCriteriaOrStr
    action: AwsJobAbortCriteriaAbortActionAwsJobAbortCriteriaOrStr
    threshold_percentage: float
    min_number_of_executed_things: int
