from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateProvisioningTemplateResponse(SdkBaseModel):
    template_arn: Optional[str] = Field(default=UNSET, alias="templateArn")
    template_name: Optional[str] = Field(default=UNSET, alias="templateName")
    default_version_id: Optional[int] = Field(default=UNSET, alias="defaultVersionId")


class CreateProvisioningTemplateResponseDict(TypedDict):
    template_arn: NotRequired[str]
    template_name: NotRequired[str]
    default_version_id: NotRequired[int]
