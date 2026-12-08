from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aws_io_t_certificate_api import StatusAwsIoTCertificateApiOrStr


class CertificateRegisterRequest(SdkBaseModel):
    certificate_pem: str = Field(alias="certificatePem")
    """The PEM of a certificate."""

    ca_certificate_pem: Optional[str] = Field(default=UNSET, alias="caCertificatePem")
    """The PEM of a certificate."""

    status: Optional[StatusAwsIoTCertificateApiOrStr] = UNSET
    """The status of the register certificate request. Valid values that you can use include <code>ACTIVE</code>,
    <code>INACTIVE</code>, and <code>REVOKED</code>."""


class CertificateRegisterRequestDict(TypedDict):
    certificate_pem: str
    ca_certificate_pem: NotRequired[str]
    status: NotRequired[StatusAwsIoTCertificateApiOrStr]
