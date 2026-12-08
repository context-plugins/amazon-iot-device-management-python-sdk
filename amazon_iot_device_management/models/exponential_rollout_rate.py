from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rate_increase_criteria_variant_venyxp import (
    RateIncreaseCriteriaVariantVenyxp,
    RateIncreaseCriteriaVariantVenyxpDict,
)


class ExponentialRolloutRate(SdkBaseModel):
    """Allows you to create an exponential rate of rollout for a job."""

    base_rate_per_minute: int = Field(alias="baseRatePerMinute")
    increment_factor: float = Field(alias="incrementFactor")
    rate_increase_criteria: RateIncreaseCriteriaVariantVenyxp = Field(alias="rateIncreaseCriteria")


class ExponentialRolloutRateDict(TypedDict):
    base_rate_per_minute: int
    increment_factor: float
    rate_increase_criteria: RateIncreaseCriteriaVariantVenyxpDict
