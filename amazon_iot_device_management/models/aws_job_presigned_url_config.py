from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AwsJobPresignedUrlConfig(SdkBaseModel):
    """Configuration information for pre-signed URLs. Valid when <code>protocols</code> contains HTTP."""

    expires_in_sec: Optional[int] = Field(default=UNSET, alias="expiresInSec")


class AwsJobPresignedUrlConfigDict(TypedDict):
    expires_in_sec: NotRequired[int]
