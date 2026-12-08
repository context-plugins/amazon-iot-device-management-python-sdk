from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.confidence_level_variant_mtiqnl import ConfidenceLevelVariantMtiqnlOrStr


class MachineLearningDetectionConfig(SdkBaseModel):
    """The configuration of an ML Detect Security Profile."""

    confidence_level: ConfidenceLevelVariantMtiqnlOrStr = Field(alias="confidenceLevel")


class MachineLearningDetectionConfigDict(TypedDict):
    confidence_level: ConfidenceLevelVariantMtiqnlOrStr
