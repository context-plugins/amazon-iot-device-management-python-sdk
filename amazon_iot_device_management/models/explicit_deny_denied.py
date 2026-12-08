from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy import Policy, PolicyDict


class ExplicitDenyDenied(SdkBaseModel):
    policies: Optional[list[Policy]] = UNSET


class ExplicitDenyDeniedDict(TypedDict):
    policies: NotRequired[list[PolicyDict]]
