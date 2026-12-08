from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AwsJobPresignedUrlConfigOtaUpdateInfo(SdkBaseModel):
    expires_in_sec: Optional[int] = Field(default=UNSET, alias="expiresInSec")


class AwsJobPresignedUrlConfigOtaUpdateInfoDict(TypedDict):
    expires_in_sec: NotRequired[int]
