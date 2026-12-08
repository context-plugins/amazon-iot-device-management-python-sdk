from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ValidationError(SdkBaseModel):
    """Information about an error found in a behavior specification."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")


class ValidationErrorDict(TypedDict):
    error_message: NotRequired[str]
