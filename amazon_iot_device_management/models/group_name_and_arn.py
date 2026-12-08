from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupNameAndArn(SdkBaseModel):
    """The name and ARN of a group."""

    group_name: Optional[str] = Field(default=UNSET, alias="groupName")
    group_arn: Optional[str] = Field(default=UNSET, alias="groupArn")


class GroupNameAndArnDict(TypedDict):
    group_name: NotRequired[str]
    group_arn: NotRequired[str]
