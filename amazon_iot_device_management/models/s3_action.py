from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.canned_access_control_list_variant_yqpsas import CannedAccessControlListVariantYqpsasOrStr


class S3Action(SdkBaseModel):
    """Describes an action to write data to an Amazon S3 bucket."""

    role_arn: str = Field(alias="roleArn")
    bucket_name: str = Field(alias="bucketName")
    key: str
    canned_acl: Optional[CannedAccessControlListVariantYqpsasOrStr] = Field(default=UNSET, alias="cannedAcl")


class S3ActionDict(TypedDict):
    role_arn: str
    bucket_name: str
    key: str
    canned_acl: NotRequired[CannedAccessControlListVariantYqpsasOrStr]
