from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .exponential_rate_aws_io_t_ota_updates_api import (
    ExponentialRateAwsIoTOtaUpdatesApi,
    ExponentialRateAwsIoTOtaUpdatesApiDict,
)


class AwsJobExecutionsRolloutConfig(SdkBaseModel):
    """Configuration for the rollout of OTA updates."""

    maximum_per_minute: Optional[int] = Field(default=UNSET, alias="maximumPerMinute")
    exponential_rate: Optional[ExponentialRateAwsIoTOtaUpdatesApi] = Field(default=UNSET, alias="exponentialRate")


class AwsJobExecutionsRolloutConfigDict(TypedDict):
    maximum_per_minute: NotRequired[int]
    exponential_rate: NotRequired[ExponentialRateAwsIoTOtaUpdatesApiDict]
