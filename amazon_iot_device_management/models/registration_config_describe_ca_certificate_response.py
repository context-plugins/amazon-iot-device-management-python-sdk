from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegistrationConfigDescribeCaCertificateResponse(SdkBaseModel):
    template_body: Optional[str] = Field(default=UNSET, alias="templateBody")
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    template_name: Optional[str] = Field(default=UNSET, alias="templateName")


class RegistrationConfigDescribeCaCertificateResponseDict(TypedDict):
    template_body: NotRequired[str]
    role_arn: NotRequired[str]
    template_name: NotRequired[str]
