from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_arns import ResourceArns, ResourceArnsDict


class RegisterThingResponse(SdkBaseModel):
    certificate_pem: Optional[str] = Field(default=UNSET, alias="certificatePem")
    resource_arns: Optional[ResourceArns] = Field(default=UNSET, alias="resourceArns")


class RegisterThingResponseDict(TypedDict):
    certificate_pem: NotRequired[str]
    resource_arns: NotRequired[ResourceArnsDict]
