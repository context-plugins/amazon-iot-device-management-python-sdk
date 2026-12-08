from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.policy_template_name_replace_default_policy_version_params import (
    PolicyTemplateNameReplaceDefaultPolicyVersionParamsOrStr,
)


class ReplaceDefaultPolicyVersionParams(SdkBaseModel):
    """Parameters to define a mitigation action that adds a blank policy to restrict permissions."""

    template_name: PolicyTemplateNameReplaceDefaultPolicyVersionParamsOrStr = Field(alias="templateName")


class ReplaceDefaultPolicyVersionParamsDict(TypedDict):
    template_name: PolicyTemplateNameReplaceDefaultPolicyVersionParamsOrStr
