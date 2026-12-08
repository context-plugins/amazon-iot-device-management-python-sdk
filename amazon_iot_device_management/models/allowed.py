from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy import Policy, PolicyDict


class Allowed(SdkBaseModel):
    """Contains information that allowed the authorization."""

    policies: Optional[list[Policy]] = UNSET


class AllowedDict(TypedDict):
    policies: NotRequired[list[PolicyDict]]
