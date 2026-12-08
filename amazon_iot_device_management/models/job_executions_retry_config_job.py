from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .retry_criteria import RetryCriteria, RetryCriteriaDict


class JobExecutionsRetryConfigJob(SdkBaseModel):
    criteria_list: list[RetryCriteria] = Field(alias="criteriaList")


class JobExecutionsRetryConfigJobDict(TypedDict):
    criteria_list: list[RetryCriteriaDict]
