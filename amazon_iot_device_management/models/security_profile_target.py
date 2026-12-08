from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SecurityProfileTarget(SdkBaseModel):
    """A target to which an alert is sent when a security profile behavior is violated."""

    arn: str


class SecurityProfileTargetDict(TypedDict):
    arn: str
