from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_job_abort_criteria import AwsJobAbortCriteria, AwsJobAbortCriteriaDict


class AwsJobAbortConfig(SdkBaseModel):
    """The criteria that determine when and how a job abort takes place."""

    abort_criteria_list: Optional[list[AwsJobAbortCriteria]] = Field(default=UNSET, alias="abortCriteriaList")


class AwsJobAbortConfigDict(TypedDict):
    abort_criteria_list: NotRequired[list[AwsJobAbortCriteriaDict]]
