from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billing_group_metadata_describe_billing_group_response import (
    BillingGroupMetadataDescribeBillingGroupResponse,
    BillingGroupMetadataDescribeBillingGroupResponseDict,
)
from .billing_group_properties_describe_billing_group_response import (
    BillingGroupPropertiesDescribeBillingGroupResponse,
    BillingGroupPropertiesDescribeBillingGroupResponseDict,
)


class DescribeBillingGroupResponse(SdkBaseModel):
    billing_group_name: Optional[str] = Field(default=UNSET, alias="billingGroupName")
    billing_group_id: Optional[str] = Field(default=UNSET, alias="billingGroupId")
    billing_group_arn: Optional[str] = Field(default=UNSET, alias="billingGroupArn")
    version: Optional[int] = UNSET
    billing_group_properties: Optional[BillingGroupPropertiesDescribeBillingGroupResponse] = Field(
        default=UNSET, alias="billingGroupProperties"
    )
    billing_group_metadata: Optional[BillingGroupMetadataDescribeBillingGroupResponse] = Field(
        default=UNSET, alias="billingGroupMetadata"
    )


class DescribeBillingGroupResponseDict(TypedDict):
    billing_group_name: NotRequired[str]
    billing_group_id: NotRequired[str]
    billing_group_arn: NotRequired[str]
    version: NotRequired[int]
    billing_group_properties: NotRequired[BillingGroupPropertiesDescribeBillingGroupResponseDict]
    billing_group_metadata: NotRequired[BillingGroupMetadataDescribeBillingGroupResponseDict]
