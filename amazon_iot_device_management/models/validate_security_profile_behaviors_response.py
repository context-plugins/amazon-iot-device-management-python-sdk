from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .validation_error import ValidationError, ValidationErrorDict


class ValidateSecurityProfileBehaviorsResponse(SdkBaseModel):
    valid: Optional[bool] = UNSET
    validation_errors: Optional[list[ValidationError]] = Field(default=UNSET, alias="validationErrors")


class ValidateSecurityProfileBehaviorsResponseDict(TypedDict):
    valid: NotRequired[bool]
    validation_errors: NotRequired[list[ValidationErrorDict]]
