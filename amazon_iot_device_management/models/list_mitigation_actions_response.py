from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .mitigation_action_identifier import MitigationActionIdentifier, MitigationActionIdentifierDict


class ListMitigationActionsResponse(SdkBaseModel):
    action_identifiers: Optional[list[MitigationActionIdentifier]] = Field(default=UNSET, alias="actionIdentifiers")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListMitigationActionsResponseDict(TypedDict):
    action_identifiers: NotRequired[list[MitigationActionIdentifierDict]]
    next_token: NotRequired[str]
