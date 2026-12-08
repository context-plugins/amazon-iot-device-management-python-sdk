from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison_operator_variant_qlcdnb import ComparisonOperatorVariantQlcdnbOrStr
from .ml_detection_config import MlDetectionConfig, MlDetectionConfigDict
from .statistical_threshold_variant_rlkksc import (
    StatisticalThresholdVariantRlkksc,
    StatisticalThresholdVariantRlkkscDict,
)
from .value import Value, ValueDict


class BehaviorCriteria(SdkBaseModel):
    """The criteria by which the behavior is determined to be normal."""

    comparison_operator: Optional[ComparisonOperatorVariantQlcdnbOrStr] = Field(
        default=UNSET, alias="comparisonOperator"
    )
    value: Optional[Value] = UNSET
    duration_seconds: Optional[int] = Field(default=UNSET, alias="durationSeconds")
    consecutive_datapoints_to_alarm: Optional[int] = Field(default=UNSET, alias="consecutiveDatapointsToAlarm")
    consecutive_datapoints_to_clear: Optional[int] = Field(default=UNSET, alias="consecutiveDatapointsToClear")
    statistical_threshold: Optional[StatisticalThresholdVariantRlkksc] = Field(
        default=UNSET, alias="statisticalThreshold"
    )
    ml_detection_config: Optional[MlDetectionConfig] = Field(default=UNSET, alias="mlDetectionConfig")


class BehaviorCriteriaDict(TypedDict):
    comparison_operator: NotRequired[ComparisonOperatorVariantQlcdnbOrStr]
    value: NotRequired[ValueDict]
    duration_seconds: NotRequired[int]
    consecutive_datapoints_to_alarm: NotRequired[int]
    consecutive_datapoints_to_clear: NotRequired[int]
    statistical_threshold: NotRequired[StatisticalThresholdVariantRlkkscDict]
    ml_detection_config: NotRequired[MlDetectionConfigDict]
