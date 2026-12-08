from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class OutgoingCertificate(SdkBaseModel):
    """A certificate that has been transferred but not yet accepted."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    certificate_id: Optional[str] = Field(default=UNSET, alias="certificateId")
    transferred_to: Optional[str] = Field(default=UNSET, alias="transferredTo")
    transfer_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="transferDate")
    transfer_message: Optional[str] = Field(default=UNSET, alias="transferMessage")
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")


class OutgoingCertificateDict(TypedDict):
    certificate_arn: NotRequired[str]
    certificate_id: NotRequired[str]
    transferred_to: NotRequired[str]
    transfer_date: NotRequired[RFC3339DateTime]
    transfer_message: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
