from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr
from .tag_model import TagModel, TagModelDict


class AuthorizerRequest(SdkBaseModel):
    authorizer_function_arn: str = Field(alias="authorizerFunctionArn")
    """The ARN of the authorizer's Lambda function."""

    token_key_name: Optional[str] = Field(default=UNSET, alias="tokenKeyName")
    """The name of the token key used to extract the token from the HTTP headers."""

    token_signing_public_keys: Optional[dict[str, str]] = Field(default=UNSET, alias="tokenSigningPublicKeys")
    """The public keys used to verify the digital signature returned by your custom authentication service."""

    status: Optional[StatusOrStr] = UNSET
    """The status of the create authorizer request."""

    tags: Optional[list[TagModel]] = UNSET
    """<p>Metadata which can be used to manage the custom authorizer.</p> <note> <p>For URI Request parameters use
    format: ...key1=value1&amp;key2=value2...</p> <p>For the CLI command-line parameter use format: &amp;&amp;tags
    "key1=value1&amp;key2=value2..."</p> <p>For the cli-input-json file use format: "tags":
    "key1=value1&amp;key2=value2..."</p> </note>"""

    signing_disabled: Optional[bool] = Field(default=UNSET, alias="signingDisabled")
    """Specifies whether IoT validates the token signature in an authorization request."""

    enable_caching_for_http: Optional[bool] = Field(default=UNSET, alias="enableCachingForHttp")
    """<p>When <code>true</code>, the result from the authorizer’s Lambda function is cached for clients that use
    persistent HTTP connections. The results are cached for the time specified by the Lambda function in
    <code>refreshAfterInSeconds</code>. This value does not affect authorization of clients that use MQTT
    connections.</p> <p>The default value is <code>false</code>.</p>"""


class AuthorizerRequestDict(TypedDict):
    authorizer_function_arn: str
    token_key_name: NotRequired[str]
    token_signing_public_keys: NotRequired[dict[str, str]]
    status: NotRequired[StatusOrStr]
    tags: NotRequired[list[TagModelDict]]
    signing_disabled: NotRequired[bool]
    enable_caching_for_http: NotRequired[bool]
