from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpcConfiguration(SdkBaseModel):
    subnet_ids: list[str] = Field(alias="subnetIds")
    security_groups: Optional[list[str]] = Field(default=UNSET, alias="securityGroups")
    vpc_id: str = Field(alias="vpcId")
    role_arn: str = Field(alias="roleArn")


class VpcConfigurationDict(TypedDict):
    subnet_ids: list[str]
    security_groups: NotRequired[list[str]]
    vpc_id: str
    role_arn: str
