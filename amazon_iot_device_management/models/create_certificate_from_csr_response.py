from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateCertificateFromCsrResponse(SdkBaseModel):
    """The output from the CreateCertificateFromCsr operation."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    certificate_id: Optional[str] = Field(default=UNSET, alias="certificateId")
    certificate_pem: Optional[str] = Field(default=UNSET, alias="certificatePem")


class CreateCertificateFromCsrResponseDict(TypedDict):
    certificate_arn: NotRequired[str]
    certificate_id: NotRequired[str]
    certificate_pem: NotRequired[str]
