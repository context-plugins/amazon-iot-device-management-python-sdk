from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate import Certificate, CertificateDict


class ListCertificatesByCaResponse(SdkBaseModel):
    """The output of the ListCertificatesByCA operation."""

    certificates: Optional[list[Certificate]] = UNSET
    next_marker: Optional[str] = Field(default=UNSET, alias="nextMarker")


class ListCertificatesByCaResponseDict(TypedDict):
    certificates: NotRequired[list[CertificateDict]]
    next_marker: NotRequired[str]
