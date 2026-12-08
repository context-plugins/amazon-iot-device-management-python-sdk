from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate import Certificate, CertificateDict


class ListCertificatesResponse(SdkBaseModel):
    """The output of the ListCertificates operation."""

    certificates: Optional[list[Certificate]] = UNSET
    next_marker: Optional[str] = Field(default=UNSET, alias="nextMarker")


class ListCertificatesResponseDict(TypedDict):
    certificates: NotRequired[list[CertificateDict]]
    next_marker: NotRequired[str]
