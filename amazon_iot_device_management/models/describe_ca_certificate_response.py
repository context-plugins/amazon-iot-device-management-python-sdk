from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate_description import CertificateDescription, CertificateDescriptionDict
from .registration_config_describe_ca_certificate_response import (
    RegistrationConfigDescribeCaCertificateResponse,
    RegistrationConfigDescribeCaCertificateResponseDict,
)


class DescribeCaCertificateResponse(SdkBaseModel):
    """The output from the DescribeCACertificate operation."""

    certificate_description: Optional[CertificateDescription] = Field(default=UNSET, alias="certificateDescription")
    registration_config: Optional[RegistrationConfigDescribeCaCertificateResponse] = Field(
        default=UNSET, alias="registrationConfig"
    )


class DescribeCaCertificateResponseDict(TypedDict):
    certificate_description: NotRequired[CertificateDescriptionDict]
    registration_config: NotRequired[RegistrationConfigDescribeCaCertificateResponseDict]
