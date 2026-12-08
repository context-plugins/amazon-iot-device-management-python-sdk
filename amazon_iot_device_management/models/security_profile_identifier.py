from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SecurityProfileIdentifier(SdkBaseModel):
    """Identifying information for a Device Defender security profile."""

    name: str
    arn: str


class SecurityProfileIdentifierDict(TypedDict):
    name: str
    arn: str
