from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Signature(SdkBaseModel):
    inline_document: Optional[str] = Field(default=UNSET, alias="inlineDocument")


class SignatureDict(TypedDict):
    inline_document: NotRequired[str]
