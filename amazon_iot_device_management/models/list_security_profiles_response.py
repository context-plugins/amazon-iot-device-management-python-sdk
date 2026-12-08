from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_profile_identifier import SecurityProfileIdentifier, SecurityProfileIdentifierDict


class ListSecurityProfilesResponse(SdkBaseModel):
    security_profile_identifiers: Optional[list[SecurityProfileIdentifier]] = Field(
        default=UNSET, alias="securityProfileIdentifiers"
    )
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListSecurityProfilesResponseDict(TypedDict):
    security_profile_identifiers: NotRequired[list[SecurityProfileIdentifierDict]]
    next_token: NotRequired[str]
