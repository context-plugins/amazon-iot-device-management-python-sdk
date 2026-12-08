from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CertificateChain(SdkBaseModel):
    certificate_name: Optional[str] = Field(default=UNSET, alias="certificateName")
    inline_document: Optional[str] = Field(default=UNSET, alias="inlineDocument")


class CertificateChainDict(TypedDict):
    certificate_name: NotRequired[str]
    inline_document: NotRequired[str]
