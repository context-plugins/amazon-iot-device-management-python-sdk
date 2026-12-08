from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .provisioning_template_version_summary import (
    ProvisioningTemplateVersionSummary,
    ProvisioningTemplateVersionSummaryDict,
)


class ListProvisioningTemplateVersionsResponse(SdkBaseModel):
    versions: Optional[list[ProvisioningTemplateVersionSummary]] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListProvisioningTemplateVersionsResponseDict(TypedDict):
    versions: NotRequired[list[ProvisioningTemplateVersionSummaryDict]]
    next_token: NotRequired[str]
