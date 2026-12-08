from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetRegistrationCodeResponse(SdkBaseModel):
    """The output from the GetRegistrationCode operation."""

    registration_code: Optional[str] = Field(default=UNSET, alias="registrationCode")


class GetRegistrationCodeResponseDict(TypedDict):
    registration_code: NotRequired[str]
