from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authorizer_summary import AuthorizerSummary, AuthorizerSummaryDict


class ListAuthorizersResponse(SdkBaseModel):
    authorizers: Optional[list[AuthorizerSummary]] = UNSET
    next_marker: Optional[str] = Field(default=UNSET, alias="nextMarker")


class ListAuthorizersResponseDict(TypedDict):
    authorizers: NotRequired[list[AuthorizerSummaryDict]]
    next_marker: NotRequired[str]
