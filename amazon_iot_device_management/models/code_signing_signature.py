from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CodeSigningSignature(SdkBaseModel):
    """Describes the signature for a file."""

    inline_document: Optional[str] = Field(default=UNSET, alias="inlineDocument")


class CodeSigningSignatureDict(TypedDict):
    inline_document: NotRequired[str]
