from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PresignedUrlConfig(SdkBaseModel):
    """Configuration for pre-signed S3 URLs."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    expires_in_sec: Optional[int] = Field(default=UNSET, alias="expiresInSec")


class PresignedUrlConfigDict(TypedDict):
    role_arn: NotRequired[str]
    expires_in_sec: NotRequired[int]
