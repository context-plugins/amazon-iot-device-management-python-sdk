from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.authorizer_status_authorizer_description import AuthorizerStatusAuthorizerDescriptionOrStr
from .token_signing_public_keys import TokenSigningPublicKeys, TokenSigningPublicKeysDict


class AuthorizerDescriptionDescribeDefaultAuthorizerResponse(SdkBaseModel):
    authorizer_name: Optional[str] = Field(default=UNSET, alias="authorizerName")
    authorizer_arn: Optional[str] = Field(default=UNSET, alias="authorizerArn")
    authorizer_function_arn: Optional[str] = Field(default=UNSET, alias="authorizerFunctionArn")
    token_key_name: Optional[str] = Field(default=UNSET, alias="tokenKeyName")
    token_signing_public_keys: Optional[TokenSigningPublicKeys] = Field(default=UNSET, alias="tokenSigningPublicKeys")
    status: Optional[AuthorizerStatusAuthorizerDescriptionOrStr] = UNSET
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    signing_disabled: Optional[bool] = Field(default=UNSET, alias="signingDisabled")
    enable_caching_for_http: Optional[bool] = Field(default=UNSET, alias="enableCachingForHttp")


class AuthorizerDescriptionDescribeDefaultAuthorizerResponseDict(TypedDict):
    authorizer_name: NotRequired[str]
    authorizer_arn: NotRequired[str]
    authorizer_function_arn: NotRequired[str]
    token_key_name: NotRequired[str]
    token_signing_public_keys: NotRequired[TokenSigningPublicKeysDict]
    status: NotRequired[AuthorizerStatusAuthorizerDescriptionOrStr]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
    signing_disabled: NotRequired[bool]
    enable_caching_for_http: NotRequired[bool]
