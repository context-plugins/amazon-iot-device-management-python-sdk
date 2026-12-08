from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_version import PolicyVersion, PolicyVersionDict


class ListPolicyVersionsResponse(SdkBaseModel):
    """The output from the ListPolicyVersions operation."""

    policy_versions: Optional[list[PolicyVersion]] = Field(default=UNSET, alias="policyVersions")


class ListPolicyVersionsResponseDict(TypedDict):
    policy_versions: NotRequired[list[PolicyVersionDict]]
