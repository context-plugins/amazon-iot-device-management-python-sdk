from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.template_type_variant_nshkjs import TemplateTypeVariantNshkjsOrStr
from .pre_provisioning_hook import PreProvisioningHook, PreProvisioningHookDict


class DescribeProvisioningTemplateResponse(SdkBaseModel):
    template_arn: Optional[str] = Field(default=UNSET, alias="templateArn")
    template_name: Optional[str] = Field(default=UNSET, alias="templateName")
    description: Optional[str] = UNSET
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    default_version_id: Optional[int] = Field(default=UNSET, alias="defaultVersionId")
    template_body: Optional[str] = Field(default=UNSET, alias="templateBody")
    enabled: Optional[bool] = UNSET
    provisioning_role_arn: Optional[str] = Field(default=UNSET, alias="provisioningRoleArn")
    pre_provisioning_hook: Optional[PreProvisioningHook] = Field(default=UNSET, alias="preProvisioningHook")
    type_: Optional[TemplateTypeVariantNshkjsOrStr] = Field(default=UNSET, alias="type")


class DescribeProvisioningTemplateResponseDict(TypedDict):
    template_arn: NotRequired[str]
    template_name: NotRequired[str]
    description: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
    default_version_id: NotRequired[int]
    template_body: NotRequired[str]
    enabled: NotRequired[bool]
    provisioning_role_arn: NotRequired[str]
    pre_provisioning_hook: NotRequired[PreProvisioningHookDict]
    type_: NotRequired[TemplateTypeVariantNshkjsOrStr]
