from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpcDestinationSummary(SdkBaseModel):
    """The summary of a virtual private cloud (VPC) destination."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="subnetIds")
    security_groups: Optional[list[str]] = Field(default=UNSET, alias="securityGroups")
    vpc_id: Optional[str] = Field(default=UNSET, alias="vpcId")
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")


class VpcDestinationSummaryDict(TypedDict):
    subnet_ids: NotRequired[list[str]]
    security_groups: NotRequired[list[str]]
    vpc_id: NotRequired[str]
    role_arn: NotRequired[str]
