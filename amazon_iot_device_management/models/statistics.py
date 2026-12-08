from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Statistics(SdkBaseModel):
    """A map of key-value pairs for all supported statistics. For issues with missing or unexpected values for this API,
    consult <a href="https://docs.aws.amazon.com/iot/latest/developerguide/fleet-indexing-troubleshooting.html"> Fleet
    indexing troubleshooting guide</a>."""

    count: Optional[int] = UNSET
    average: Optional[float] = UNSET
    sum: Optional[float] = UNSET
    minimum: Optional[float] = UNSET
    maximum: Optional[float] = UNSET
    sum_of_squares: Optional[float] = Field(default=UNSET, alias="sumOfSquares")
    variance: Optional[float] = UNSET
    std_deviation: Optional[float] = Field(default=UNSET, alias="stdDeviation")


class StatisticsDict(TypedDict):
    count: NotRequired[int]
    average: NotRequired[float]
    sum: NotRequired[float]
    minimum: NotRequired[float]
    maximum: NotRequired[float]
    sum_of_squares: NotRequired[float]
    variance: NotRequired[float]
    std_deviation: NotRequired[float]
