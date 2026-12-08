from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .details_map import DetailsMap, DetailsMapDict


class JobExecutionStatusDetails(SdkBaseModel):
    """Details of the job execution status."""

    details_map: Optional[DetailsMap] = Field(default=UNSET, alias="detailsMap")


class JobExecutionStatusDetailsDict(TypedDict):
    details_map: NotRequired[DetailsMapDict]
