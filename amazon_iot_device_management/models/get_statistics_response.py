from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .statistics_get_statistics_response import StatisticsGetStatisticsResponse, StatisticsGetStatisticsResponseDict


class GetStatisticsResponse(SdkBaseModel):
    statistics: Optional[StatisticsGetStatisticsResponse] = UNSET


class GetStatisticsResponseDict(TypedDict):
    statistics: NotRequired[StatisticsGetStatisticsResponseDict]
