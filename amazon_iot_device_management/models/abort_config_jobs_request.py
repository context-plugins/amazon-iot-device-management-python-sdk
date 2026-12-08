from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .abort_criteria import AbortCriteria, AbortCriteriaDict


class AbortConfigJobsRequest(SdkBaseModel):
    """The criteria that determine when and how a job abort takes place."""

    criteria_list: Optional[list[AbortCriteria]] = Field(default=UNSET, alias="criteriaList")


class AbortConfigJobsRequestDict(TypedDict):
    criteria_list: NotRequired[list[AbortCriteriaDict]]
