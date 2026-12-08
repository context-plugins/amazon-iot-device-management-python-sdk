from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy import Policy, PolicyDict


class ListPoliciesResponse(SdkBaseModel):
    """The output from the ListPolicies operation."""

    policies: Optional[list[Policy]] = UNSET
    next_marker: Optional[str] = Field(default=UNSET, alias="nextMarker")


class ListPoliciesResponseDict(TypedDict):
    policies: NotRequired[list[PolicyDict]]
    next_marker: NotRequired[str]
