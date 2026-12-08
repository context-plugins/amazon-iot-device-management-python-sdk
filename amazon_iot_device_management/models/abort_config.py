from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .abort_criteria import AbortCriteria, AbortCriteriaDict


class AbortConfig(SdkBaseModel):
    """The criteria that determine when and how a job abort takes place."""

    criteria_list: list[AbortCriteria] = Field(alias="criteriaList")


class AbortConfigDict(TypedDict):
    criteria_list: list[AbortCriteriaDict]
