from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .key_pair_create_provisioning_claim_response import (
    KeyPairCreateProvisioningClaimResponse,
    KeyPairCreateProvisioningClaimResponseDict,
)


class CreateProvisioningClaimResponse(SdkBaseModel):
    certificate_id: Optional[str] = Field(default=UNSET, alias="certificateId")
    certificate_pem: Optional[str] = Field(default=UNSET, alias="certificatePem")
    key_pair: Optional[KeyPairCreateProvisioningClaimResponse] = Field(default=UNSET, alias="keyPair")
    expiration: Optional[RFC3339DateTime] = UNSET


class CreateProvisioningClaimResponseDict(TypedDict):
    certificate_id: NotRequired[str]
    certificate_pem: NotRequired[str]
    key_pair: NotRequired[KeyPairCreateProvisioningClaimResponseDict]
    expiration: NotRequired[RFC3339DateTime]
