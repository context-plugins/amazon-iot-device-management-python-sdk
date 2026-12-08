from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CodeSigningCertificateChain(SdkBaseModel):
    """Describes the certificate chain being used when code signing a file."""

    certificate_name: Optional[str] = Field(default=UNSET, alias="certificateName")
    inline_document: Optional[str] = Field(default=UNSET, alias="inlineDocument")


class CodeSigningCertificateChainDict(TypedDict):
    certificate_name: NotRequired[str]
    inline_document: NotRequired[str]
