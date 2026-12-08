from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .abort_criteria import AbortCriteria, AbortCriteriaDict


class AbortConfigJob(SdkBaseModel):
    criteria_list: list[AbortCriteria] = Field(alias="criteriaList")


class AbortConfigJobDict(TypedDict):
    criteria_list: list[AbortCriteriaDict]
