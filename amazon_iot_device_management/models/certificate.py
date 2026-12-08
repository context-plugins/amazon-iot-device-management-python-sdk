from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.certificate_mode_certificate import CertificateModeCertificateOrStr
from .enums.certificate_status_certificate import CertificateStatusCertificateOrStr


class Certificate(SdkBaseModel):
    """Information about a certificate."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    certificate_id: Optional[str] = Field(default=UNSET, alias="certificateId")
    status: Optional[CertificateStatusCertificateOrStr] = UNSET
    certificate_mode: Optional[CertificateModeCertificateOrStr] = Field(default=UNSET, alias="certificateMode")
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")


class CertificateDict(TypedDict):
    certificate_arn: NotRequired[str]
    certificate_id: NotRequired[str]
    status: NotRequired[CertificateStatusCertificateOrStr]
    certificate_mode: NotRequired[CertificateModeCertificateOrStr]
    creation_date: NotRequired[RFC3339DateTime]
