from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StatisticsGetStatisticsResponse(SdkBaseModel):
    count: Optional[int] = UNSET
    average: Optional[float] = UNSET
    sum: Optional[float] = UNSET
    minimum: Optional[float] = UNSET
    maximum: Optional[float] = UNSET
    sum_of_squares: Optional[float] = Field(default=UNSET, alias="sumOfSquares")
    variance: Optional[float] = UNSET
    std_deviation: Optional[float] = Field(default=UNSET, alias="stdDeviation")


class StatisticsGetStatisticsResponseDict(TypedDict):
    count: NotRequired[int]
    average: NotRequired[float]
    sum: NotRequired[float]
    minimum: NotRequired[float]
    maximum: NotRequired[float]
    sum_of_squares: NotRequired[float]
    variance: NotRequired[float]
    std_deviation: NotRequired[float]
