from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.confidence_level_variant_mtiqnl import ConfidenceLevelVariantMtiqnlOrStr


class ViolationEventAdditionalInfoViolationEvent(SdkBaseModel):
    confidence_level: Optional[ConfidenceLevelVariantMtiqnlOrStr] = Field(default=UNSET, alias="confidenceLevel")


class ViolationEventAdditionalInfoViolationEventDict(TypedDict):
    confidence_level: NotRequired[ConfidenceLevelVariantMtiqnlOrStr]
