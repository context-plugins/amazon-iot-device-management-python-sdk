from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EffectivePoliciesRequest(SdkBaseModel):
    principal: Optional[str] = UNSET
    """The principal. Valid principals are CertificateArn
    (arn:aws:iot:<i>region</i>:<i>accountId</i>:cert/<i>certificateId</i>), thingGroupArn
    (arn:aws:iot:<i>region</i>:<i>accountId</i>:thinggroup/<i>groupName</i>) and CognitoId (<i>region</i>:<i>id</i>)."""

    cognito_identity_pool_id: Optional[str] = Field(default=UNSET, alias="cognitoIdentityPoolId")
    """The Cognito identity pool ID."""


class EffectivePoliciesRequestDict(TypedDict):
    principal: NotRequired[str]
    cognito_identity_pool_id: NotRequired[str]
