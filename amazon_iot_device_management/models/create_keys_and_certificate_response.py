from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .key_pair_create_keys_and_certificate_response import (
    KeyPairCreateKeysAndCertificateResponse,
    KeyPairCreateKeysAndCertificateResponseDict,
)


class CreateKeysAndCertificateResponse(SdkBaseModel):
    """The output of the CreateKeysAndCertificate operation."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    certificate_id: Optional[str] = Field(default=UNSET, alias="certificateId")
    certificate_pem: Optional[str] = Field(default=UNSET, alias="certificatePem")
    key_pair: Optional[KeyPairCreateKeysAndCertificateResponse] = Field(default=UNSET, alias="keyPair")


class CreateKeysAndCertificateResponseDict(TypedDict):
    certificate_arn: NotRequired[str]
    certificate_id: NotRequired[str]
    certificate_pem: NotRequired[str]
    key_pair: NotRequired[KeyPairCreateKeysAndCertificateResponseDict]
