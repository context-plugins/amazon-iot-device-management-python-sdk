from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PolicyVersionIdentifier(SdkBaseModel):
    """Information about the version of the policy associated with the resource."""

    policy_name: Optional[str] = Field(default=UNSET, alias="policyName")
    policy_version_id: Optional[str] = Field(default=UNSET, alias="policyVersionId")


class PolicyVersionIdentifierDict(TypedDict):
    policy_name: NotRequired[str]
    policy_version_id: NotRequired[str]
