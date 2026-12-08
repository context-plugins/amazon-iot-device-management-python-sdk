from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .retry_criteria import RetryCriteria, RetryCriteriaDict


class JobExecutionsRetryConfigJobTemplatesRequest(SdkBaseModel):
    """The configuration that determines how many retries are allowed for each failure type for a job."""

    criteria_list: Optional[list[RetryCriteria]] = Field(default=UNSET, alias="criteriaList")


class JobExecutionsRetryConfigJobTemplatesRequestDict(TypedDict):
    criteria_list: NotRequired[list[RetryCriteriaDict]]
