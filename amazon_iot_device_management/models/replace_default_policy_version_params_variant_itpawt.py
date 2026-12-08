from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.policy_template_name_replace_default_policy_version_params import (
    PolicyTemplateNameReplaceDefaultPolicyVersionParamsOrStr,
)


class ReplaceDefaultPolicyVersionParamsVariantItpawt(SdkBaseModel):
    template_name: PolicyTemplateNameReplaceDefaultPolicyVersionParamsOrStr = Field(alias="templateName")


class ReplaceDefaultPolicyVersionParamsVariantItpawtDict(TypedDict):
    template_name: PolicyTemplateNameReplaceDefaultPolicyVersionParamsOrStr
