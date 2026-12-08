from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.ca_certificate_status_ca_certificate import CaCertificateStatusCaCertificateOrStr


class CaCertificate(SdkBaseModel):
    """A CA certificate."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    certificate_id: Optional[str] = Field(default=UNSET, alias="certificateId")
    status: Optional[CaCertificateStatusCaCertificateOrStr] = UNSET
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")


class CaCertificateDict(TypedDict):
    certificate_arn: NotRequired[str]
    certificate_id: NotRequired[str]
    status: NotRequired[CaCertificateStatusCaCertificateOrStr]
    creation_date: NotRequired[RFC3339DateTime]
