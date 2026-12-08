from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SigV4Authorization(SdkBaseModel):
    """For more information, see <a
    href="https://docs.aws.amazon.com/general/latest/gr/signature-version-4.html">Signature Version 4 signing
    process</a>."""

    signing_region: str = Field(alias="signingRegion")
    service_name: str = Field(alias="serviceName")
    role_arn: str = Field(alias="roleArn")


class SigV4AuthorizationDict(TypedDict):
    signing_region: str
    service_name: str
    role_arn: str
