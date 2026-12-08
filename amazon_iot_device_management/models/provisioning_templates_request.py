from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr
from .pre_provisioning_hook_provisioning_templates_request import (
    PreProvisioningHookProvisioningTemplatesRequest,
    PreProvisioningHookProvisioningTemplatesRequestDict,
)
from .tag_model import TagModel, TagModelDict


class ProvisioningTemplatesRequest(SdkBaseModel):
    template_name: str = Field(alias="templateName")
    """The name of the provisioning template."""

    description: Optional[str] = UNSET
    """The description of the provisioning template."""

    template_body: str = Field(alias="templateBody")
    """The JSON formatted contents of the provisioning template."""

    enabled: Optional[bool] = UNSET
    """True to enable the provisioning template, otherwise false."""

    provisioning_role_arn: str = Field(alias="provisioningRoleArn")
    """The role ARN for the role associated with the provisioning template. This IoT role grants permission to provision
    a device."""

    pre_provisioning_hook: Optional[PreProvisioningHookProvisioningTemplatesRequest] = Field(
        default=UNSET, alias="preProvisioningHook"
    )
    """Structure that contains <code>payloadVersion</code> and <code>targetArn</code>."""

    tags: Optional[list[TagModel]] = UNSET
    """<p>Metadata which can be used to manage the provisioning template.</p> <note> <p>For URI Request parameters use
    format: ...key1=value1&amp;key2=value2...</p> <p>For the CLI command-line parameter use format: &amp;&amp;tags
    "key1=value1&amp;key2=value2..."</p> <p>For the cli-input-json file use format: "tags":
    "key1=value1&amp;key2=value2..."</p> </note>"""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    """The type you define in a provisioning template. You can create a template with only one type. You can't change
    the template type after its creation. The default value is <code>FLEET_PROVISIONING</code>. For more information
    about provisioning template, see: <a
    href="https://docs.aws.amazon.com/iot/latest/developerguide/provision-template.html">Provisioning template</a>."""


class ProvisioningTemplatesRequestDict(TypedDict):
    template_name: str
    description: NotRequired[str]
    template_body: str
    enabled: NotRequired[bool]
    provisioning_role_arn: str
    pre_provisioning_hook: NotRequired[PreProvisioningHookProvisioningTemplatesRequestDict]
    tags: NotRequired[list[TagModelDict]]
    type_: NotRequired[TypeOrStr]
