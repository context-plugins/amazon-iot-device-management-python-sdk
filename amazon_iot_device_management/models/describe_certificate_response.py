from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate_description_describe_certificate_response import (
    CertificateDescriptionDescribeCertificateResponse,
    CertificateDescriptionDescribeCertificateResponseDict,
)


class DescribeCertificateResponse(SdkBaseModel):
    """The output of the DescribeCertificate operation."""

    certificate_description: Optional[CertificateDescriptionDescribeCertificateResponse] = Field(
        default=UNSET, alias="certificateDescription"
    )


class DescribeCertificateResponseDict(TypedDict):
    certificate_description: NotRequired[CertificateDescriptionDescribeCertificateResponseDict]
