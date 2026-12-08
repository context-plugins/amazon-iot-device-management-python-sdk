from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ca_certificate import CaCertificate, CaCertificateDict


class ListCaCertificatesResponse(SdkBaseModel):
    """The output from the ListCACertificates operation."""

    certificates: Optional[list[CaCertificate]] = UNSET
    next_marker: Optional[str] = Field(default=UNSET, alias="nextMarker")


class ListCaCertificatesResponseDict(TypedDict):
    certificates: NotRequired[list[CaCertificateDict]]
    next_marker: NotRequired[str]
