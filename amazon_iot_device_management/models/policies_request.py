from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class PoliciesRequest(SdkBaseModel):
    policy_document: str = Field(alias="policyDocument")
    """The JSON document that describes the policy. <b>policyDocument</b> must have a minimum length of 1, with a
    maximum length of 2048, excluding whitespace."""

    tags: Optional[list[TagModel]] = UNSET
    """<p>Metadata which can be used to manage the policy.</p> <note> <p>For URI Request parameters use format:
    ...key1=value1&amp;key2=value2...</p> <p>For the CLI command-line parameter use format: &amp;&amp;tags
    "key1=value1&amp;key2=value2..."</p> <p>For the cli-input-json file use format: "tags":
    "key1=value1&amp;key2=value2..."</p> </note>"""


class PoliciesRequestDict(TypedDict):
    policy_document: str
    tags: NotRequired[list[TagModelDict]]
