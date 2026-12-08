from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .behavior_model_training_summary import BehaviorModelTrainingSummary, BehaviorModelTrainingSummaryDict


class GetBehaviorModelTrainingSummariesResponse(SdkBaseModel):
    summaries: Optional[list[BehaviorModelTrainingSummary]] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class GetBehaviorModelTrainingSummariesResponseDict(TypedDict):
    summaries: NotRequired[list[BehaviorModelTrainingSummaryDict]]
    next_token: NotRequired[str]
