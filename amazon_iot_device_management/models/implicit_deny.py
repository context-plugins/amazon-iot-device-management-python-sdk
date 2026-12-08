from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy import Policy, PolicyDict


class ImplicitDeny(SdkBaseModel):
    """Information that implicitly denies authorization. When policy doesn't explicitly deny or allow an action on a
    resource it is considered an implicit deny."""

    policies: Optional[list[Policy]] = UNSET


class ImplicitDenyDict(TypedDict):
    policies: NotRequired[list[PolicyDict]]
