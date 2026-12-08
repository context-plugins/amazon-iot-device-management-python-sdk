from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateBillingGroupResponse(SdkBaseModel):
    billing_group_name: Optional[str] = Field(default=UNSET, alias="billingGroupName")
    billing_group_arn: Optional[str] = Field(default=UNSET, alias="billingGroupArn")
    billing_group_id: Optional[str] = Field(default=UNSET, alias="billingGroupId")


class CreateBillingGroupResponseDict(TypedDict):
    billing_group_name: NotRequired[str]
    billing_group_arn: NotRequired[str]
    billing_group_id: NotRequired[str]
