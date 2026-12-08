from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy import Policy, PolicyDict


class ImplicitDenyDenied(SdkBaseModel):
    policies: Optional[list[Policy]] = UNSET


class ImplicitDenyDeniedDict(TypedDict):
    policies: NotRequired[list[PolicyDict]]
