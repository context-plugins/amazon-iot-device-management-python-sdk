from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.model_status_behavior_model_training_summary import ModelStatusBehaviorModelTrainingSummaryOrStr


class BehaviorModelTrainingSummary(SdkBaseModel):
    """The summary of an ML Detect behavior model."""

    security_profile_name: Optional[str] = Field(default=UNSET, alias="securityProfileName")
    behavior_name: Optional[str] = Field(default=UNSET, alias="behaviorName")
    training_data_collection_start_date: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="trainingDataCollectionStartDate"
    )
    model_status: Optional[ModelStatusBehaviorModelTrainingSummaryOrStr] = Field(default=UNSET, alias="modelStatus")
    datapoints_collection_percentage: Optional[float] = Field(default=UNSET, alias="datapointsCollectionPercentage")
    last_model_refresh_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModelRefreshDate")


class BehaviorModelTrainingSummaryDict(TypedDict):
    security_profile_name: NotRequired[str]
    behavior_name: NotRequired[str]
    training_data_collection_start_date: NotRequired[RFC3339DateTime]
    model_status: NotRequired[ModelStatusBehaviorModelTrainingSummaryOrStr]
    datapoints_collection_percentage: NotRequired[float]
    last_model_refresh_date: NotRequired[RFC3339DateTime]
