from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ProvisioningTemplateVersionSummary(SdkBaseModel):
    """A summary of information about a fleet provision template version."""

    version_id: Optional[int] = Field(default=UNSET, alias="versionId")
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    is_default_version: Optional[bool] = Field(default=UNSET, alias="isDefaultVersion")


class ProvisioningTemplateVersionSummaryDict(TypedDict):
    version_id: NotRequired[int]
    creation_date: NotRequired[RFC3339DateTime]
    is_default_version: NotRequired[bool]
