from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class RoleAliasesRequest(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The role ARN."""

    credential_duration_seconds: Optional[int] = Field(default=UNSET, alias="credentialDurationSeconds")
    """<p>How long (in seconds) the credentials will be valid. The default value is 3,600 seconds.</p> <p>This value
    must be less than or equal to the maximum session duration of the IAM role that the role alias references.</p>"""

    tags: Optional[list[TagModel]] = UNSET
    """<p>Metadata which can be used to manage the role alias.</p> <note> <p>For URI Request parameters use format:
    ...key1=value1&amp;key2=value2...</p> <p>For the CLI command-line parameter use format: &amp;&amp;tags
    "key1=value1&amp;key2=value2..."</p> <p>For the cli-input-json file use format: "tags":
    "key1=value1&amp;key2=value2..."</p> </note>"""


class RoleAliasesRequestDict(TypedDict):
    role_arn: str
    credential_duration_seconds: NotRequired[int]
    tags: NotRequired[list[TagModelDict]]
