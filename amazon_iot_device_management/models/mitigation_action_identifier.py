from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class MitigationActionIdentifier(SdkBaseModel):
    """Information that identifies a mitigation action. This information is returned by ListMitigationActions."""

    action_name: Optional[str] = Field(default=UNSET, alias="actionName")
    action_arn: Optional[str] = Field(default=UNSET, alias="actionArn")
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")


class MitigationActionIdentifierDict(TypedDict):
    action_name: NotRequired[str]
    action_arn: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
