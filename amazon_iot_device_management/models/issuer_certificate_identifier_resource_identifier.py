from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IssuerCertificateIdentifierResourceIdentifier(SdkBaseModel):
    issuer_certificate_subject: Optional[str] = Field(default=UNSET, alias="issuerCertificateSubject")
    issuer_id: Optional[str] = Field(default=UNSET, alias="issuerId")
    issuer_certificate_serial_number: Optional[str] = Field(default=UNSET, alias="issuerCertificateSerialNumber")


class IssuerCertificateIdentifierResourceIdentifierDict(TypedDict):
    issuer_certificate_subject: NotRequired[str]
    issuer_id: NotRequired[str]
    issuer_certificate_serial_number: NotRequired[str]
