from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate_chain import CertificateChain, CertificateChainDict
from .signature import Signature, SignatureDict


class CustomCodeSigning(SdkBaseModel):
    """Describes a custom method used to code sign a file."""

    signature: Optional[Signature] = UNSET
    certificate_chain: Optional[CertificateChain] = Field(default=UNSET, alias="certificateChain")
    hash_algorithm: Optional[str] = Field(default=UNSET, alias="hashAlgorithm")
    signature_algorithm: Optional[str] = Field(default=UNSET, alias="signatureAlgorithm")


class CustomCodeSigningDict(TypedDict):
    signature: NotRequired[SignatureDict]
    certificate_chain: NotRequired[CertificateChainDict]
    hash_algorithm: NotRequired[str]
    signature_algorithm: NotRequired[str]
