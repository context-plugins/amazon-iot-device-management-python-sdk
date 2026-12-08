from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.template_type_variant_nshkjs import TemplateTypeVariantNshkjsOrStr


class ProvisioningTemplateSummary(SdkBaseModel):
    """A summary of information about a provisioning template."""

    template_arn: Optional[str] = Field(default=UNSET, alias="templateArn")
    template_name: Optional[str] = Field(default=UNSET, alias="templateName")
    description: Optional[str] = UNSET
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    enabled: Optional[bool] = UNSET
    type_: Optional[TemplateTypeVariantNshkjsOrStr] = Field(default=UNSET, alias="type")


class ProvisioningTemplateSummaryDict(TypedDict):
    template_arn: NotRequired[str]
    template_name: NotRequired[str]
    description: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
    enabled: NotRequired[bool]
    type_: NotRequired[TemplateTypeVariantNshkjsOrStr]
