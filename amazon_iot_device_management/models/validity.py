from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Validity(SdkBaseModel):
    not_before: Optional[RFC3339DateTime] = Field(default=UNSET, alias="notBefore")
    not_after: Optional[RFC3339DateTime] = Field(default=UNSET, alias="notAfter")


class ValidityDict(TypedDict):
    not_before: NotRequired[RFC3339DateTime]
    not_after: NotRequired[RFC3339DateTime]
