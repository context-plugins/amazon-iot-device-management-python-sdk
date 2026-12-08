from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy import Policy, PolicyDict


class AllowedAuthResult(SdkBaseModel):
    policies: Optional[list[Policy]] = UNSET


class AllowedAuthResultDict(TypedDict):
    policies: NotRequired[list[PolicyDict]]
