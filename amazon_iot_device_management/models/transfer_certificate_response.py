from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TransferCertificateResponse(SdkBaseModel):
    """The output from the TransferCertificate operation."""

    transferred_certificate_arn: Optional[str] = Field(default=UNSET, alias="transferredCertificateArn")


class TransferCertificateResponseDict(TypedDict):
    transferred_certificate_arn: NotRequired[str]
