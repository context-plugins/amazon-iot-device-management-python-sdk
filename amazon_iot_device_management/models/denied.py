from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .explicit_deny_denied import ExplicitDenyDenied, ExplicitDenyDeniedDict
from .implicit_deny_denied import ImplicitDenyDenied, ImplicitDenyDeniedDict


class Denied(SdkBaseModel):
    """Contains information that denied the authorization."""

    implicit_deny: Optional[ImplicitDenyDenied] = Field(default=UNSET, alias="implicitDeny")
    explicit_deny: Optional[ExplicitDenyDenied] = Field(default=UNSET, alias="explicitDeny")


class DeniedDict(TypedDict):
    implicit_deny: NotRequired[ImplicitDenyDeniedDict]
    explicit_deny: NotRequired[ExplicitDenyDeniedDict]
