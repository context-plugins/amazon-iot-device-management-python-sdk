from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attributes import Attributes, AttributesDict


class AttributePayload(SdkBaseModel):
    """The attribute payload."""

    attributes: Optional[Attributes] = UNSET
    merge: Optional[bool] = UNSET


class AttributePayloadDict(TypedDict):
    attributes: NotRequired[AttributesDict]
    merge: NotRequired[bool]
