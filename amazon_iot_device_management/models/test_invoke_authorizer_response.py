from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TestInvokeAuthorizerResponse(SdkBaseModel):
    is_authenticated: Optional[bool] = Field(default=UNSET, alias="isAuthenticated")
    principal_id: Optional[str] = Field(default=UNSET, alias="principalId")
    policy_documents: Optional[list[str]] = Field(default=UNSET, alias="policyDocuments")
    refresh_after_in_seconds: Optional[int] = Field(default=UNSET, alias="refreshAfterInSeconds")
    disconnect_after_in_seconds: Optional[int] = Field(default=UNSET, alias="disconnectAfterInSeconds")


class TestInvokeAuthorizerResponseDict(TypedDict):
    is_authenticated: NotRequired[bool]
    principal_id: NotRequired[str]
    policy_documents: NotRequired[list[str]]
    refresh_after_in_seconds: NotRequired[int]
    disconnect_after_in_seconds: NotRequired[int]
