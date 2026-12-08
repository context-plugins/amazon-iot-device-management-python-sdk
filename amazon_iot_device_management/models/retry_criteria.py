from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.retryable_failure_type_retry_criteria import RetryableFailureTypeRetryCriteriaOrStr


class RetryCriteria(SdkBaseModel):
    """The criteria that determines how many retries are allowed for each failure type for a job."""

    failure_type: RetryableFailureTypeRetryCriteriaOrStr = Field(alias="failureType")
    number_of_retries: int = Field(alias="numberOfRetries")


class RetryCriteriaDict(TypedDict):
    failure_type: RetryableFailureTypeRetryCriteriaOrStr
    number_of_retries: int
