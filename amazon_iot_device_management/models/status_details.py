from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .details_map import DetailsMap, DetailsMapDict


class StatusDetails(SdkBaseModel):
    details_map: Optional[DetailsMap] = Field(default=UNSET, alias="detailsMap")


class StatusDetailsDict(TypedDict):
    details_map: NotRequired[DetailsMapDict]
