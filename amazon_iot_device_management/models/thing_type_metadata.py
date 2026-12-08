from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ThingTypeMetadata(SdkBaseModel):
    """The ThingTypeMetadata contains additional information about the thing type including: creation date and time, a
    value indicating whether the thing type is deprecated, and a date and time when time was deprecated."""

    deprecated: Optional[bool] = UNSET
    deprecation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="deprecationDate")
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")


class ThingTypeMetadataDict(TypedDict):
    deprecated: NotRequired[bool]
    deprecation_date: NotRequired[RFC3339DateTime]
    creation_date: NotRequired[RFC3339DateTime]
