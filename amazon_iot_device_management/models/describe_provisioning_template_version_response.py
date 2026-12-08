from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DescribeProvisioningTemplateVersionResponse(SdkBaseModel):
    version_id: Optional[int] = Field(default=UNSET, alias="versionId")
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    template_body: Optional[str] = Field(default=UNSET, alias="templateBody")
    is_default_version: Optional[bool] = Field(default=UNSET, alias="isDefaultVersion")


class DescribeProvisioningTemplateVersionResponseDict(TypedDict):
    version_id: NotRequired[int]
    creation_date: NotRequired[RFC3339DateTime]
    template_body: NotRequired[str]
    is_default_version: NotRequired[bool]
