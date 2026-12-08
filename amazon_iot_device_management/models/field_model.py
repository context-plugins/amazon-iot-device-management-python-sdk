from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.field_type_field import FieldTypeFieldOrStr


class FieldModel(SdkBaseModel):
    """Describes the name and data type at a field."""

    name: Optional[str] = UNSET
    type_: Optional[FieldTypeFieldOrStr] = Field(default=UNSET, alias="type")


class FieldModelDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[FieldTypeFieldOrStr]
