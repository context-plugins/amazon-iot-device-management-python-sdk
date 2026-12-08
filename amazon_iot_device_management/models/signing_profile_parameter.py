from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SigningProfileParameter(SdkBaseModel):
    """Describes the code-signing profile."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    platform: Optional[str] = UNSET
    certificate_path_on_device: Optional[str] = Field(default=UNSET, alias="certificatePathOnDevice")


class SigningProfileParameterDict(TypedDict):
    certificate_arn: NotRequired[str]
    platform: NotRequired[str]
    certificate_path_on_device: NotRequired[str]
