from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PolicyVersion(SdkBaseModel):
    """Describes a policy version."""

    version_id: Optional[str] = Field(default=UNSET, alias="versionId")
    is_default_version: Optional[bool] = Field(default=UNSET, alias="isDefaultVersion")
    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createDate")


class PolicyVersionDict(TypedDict):
    version_id: NotRequired[str]
    is_default_version: NotRequired[bool]
    create_date: NotRequired[RFC3339DateTime]
