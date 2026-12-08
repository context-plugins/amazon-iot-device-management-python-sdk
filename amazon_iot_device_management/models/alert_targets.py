from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkTypedExtrasModel
from .alert_target import AlertTarget, AlertTargetDict


class AlertTargets(SdkTypedExtrasModel):
    alert_target_arn: str = Field(alias="alertTargetArn")
    role_arn: str = Field(alias="roleArn")
    __pydantic_extra__: dict[str, AlertTarget] = Field(init=False)


class AlertTargetsDict(TypedDict, extra_items=AlertTargetDict):  # type: ignore[call-arg, unused-ignore]
    alert_target_arn: str
    role_arn: str
