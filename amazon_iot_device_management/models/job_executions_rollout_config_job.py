from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .exponential_rate import ExponentialRate, ExponentialRateDict


class JobExecutionsRolloutConfigJob(SdkBaseModel):
    maximum_per_minute: Optional[int] = Field(default=UNSET, alias="maximumPerMinute")
    exponential_rate: Optional[ExponentialRate] = Field(default=UNSET, alias="exponentialRate")


class JobExecutionsRolloutConfigJobDict(TypedDict):
    maximum_per_minute: NotRequired[int]
    exponential_rate: NotRequired[ExponentialRateDict]
