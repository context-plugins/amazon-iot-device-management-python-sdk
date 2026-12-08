from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegisterCertificateResponse(SdkBaseModel):
    """The output from the RegisterCertificate operation."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    certificate_id: Optional[str] = Field(default=UNSET, alias="certificateId")


class RegisterCertificateResponseDict(TypedDict):
    certificate_arn: NotRequired[str]
    certificate_id: NotRequired[str]
