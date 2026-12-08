from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TargetPoliciesRequest(SdkBaseModel):
    target: str
    """The <a href="https://docs.aws.amazon.com/iot/latest/developerguide/security-iam.html">identity</a> to which the
    policy is attached. For example, a thing group or a certificate."""


class TargetPoliciesRequestDict(TypedDict):
    target: str
