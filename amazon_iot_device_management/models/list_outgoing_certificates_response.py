from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .outgoing_certificate import OutgoingCertificate, OutgoingCertificateDict


class ListOutgoingCertificatesResponse(SdkBaseModel):
    """The output from the ListOutgoingCertificates operation."""

    outgoing_certificates: Optional[list[OutgoingCertificate]] = Field(default=UNSET, alias="outgoingCertificates")
    next_marker: Optional[str] = Field(default=UNSET, alias="nextMarker")


class ListOutgoingCertificatesResponseDict(TypedDict):
    outgoing_certificates: NotRequired[list[OutgoingCertificateDict]]
    next_marker: NotRequired[str]
