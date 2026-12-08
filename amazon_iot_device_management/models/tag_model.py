from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagModel(SdkBaseModel):
    """A set of key/value pairs that are used to manage the resource."""

    key: str = Field(alias="Key")
    value: Optional[str] = Field(default=UNSET, alias="Value")


class TagModelDict(TypedDict):
    key: str
    value: NotRequired[str]
