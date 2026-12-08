from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Sigv4(SdkBaseModel):
    signing_region: str = Field(alias="signingRegion")
    service_name: str = Field(alias="serviceName")
    role_arn: str = Field(alias="roleArn")


class Sigv4Dict(TypedDict):
    signing_region: str
    service_name: str
    role_arn: str
