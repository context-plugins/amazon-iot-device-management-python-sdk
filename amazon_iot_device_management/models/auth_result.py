from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .allowed_auth_result import AllowedAuthResult, AllowedAuthResultDict
from .auth_info_auth_result import AuthInfoAuthResult, AuthInfoAuthResultDict
from .denied_auth_result import DeniedAuthResult, DeniedAuthResultDict
from .enums.auth_decision_auth_result import AuthDecisionAuthResultOrStr


class AuthResult(SdkBaseModel):
    """The authorizer result."""

    auth_info: Optional[AuthInfoAuthResult] = Field(default=UNSET, alias="authInfo")
    allowed: Optional[AllowedAuthResult] = UNSET
    denied: Optional[DeniedAuthResult] = UNSET
    auth_decision: Optional[AuthDecisionAuthResultOrStr] = Field(default=UNSET, alias="authDecision")
    missing_context_values: Optional[list[str]] = Field(default=UNSET, alias="missingContextValues")


class AuthResultDict(TypedDict):
    auth_info: NotRequired[AuthInfoAuthResultDict]
    allowed: NotRequired[AllowedAuthResultDict]
    denied: NotRequired[DeniedAuthResultDict]
    auth_decision: NotRequired[AuthDecisionAuthResultOrStr]
    missing_context_values: NotRequired[list[str]]
