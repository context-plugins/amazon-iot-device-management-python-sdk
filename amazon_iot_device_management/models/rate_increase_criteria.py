from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RateIncreaseCriteria(SdkBaseModel):
    """Allows you to define a criteria to initiate the increase in rate of rollout for a job."""

    number_of_notified_things: Optional[int] = Field(default=UNSET, alias="numberOfNotifiedThings")
    number_of_succeeded_things: Optional[int] = Field(default=UNSET, alias="numberOfSucceededThings")


class RateIncreaseCriteriaDict(TypedDict):
    number_of_notified_things: NotRequired[int]
    number_of_succeeded_things: NotRequired[int]
