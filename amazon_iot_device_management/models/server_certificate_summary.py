from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.server_certificate_status_server_certificate_summary import (
    ServerCertificateStatusServerCertificateSummaryOrStr,
)


class ServerCertificateSummary(SdkBaseModel):
    """An object that contains information about a server certificate."""

    server_certificate_arn: Optional[str] = Field(default=UNSET, alias="serverCertificateArn")
    server_certificate_status: Optional[ServerCertificateStatusServerCertificateSummaryOrStr] = Field(
        default=UNSET, alias="serverCertificateStatus"
    )
    server_certificate_status_detail: Optional[str] = Field(default=UNSET, alias="serverCertificateStatusDetail")


class ServerCertificateSummaryDict(TypedDict):
    server_certificate_arn: NotRequired[str]
    server_certificate_status: NotRequired[ServerCertificateStatusServerCertificateSummaryOrStr]
    server_certificate_status_detail: NotRequired[str]
