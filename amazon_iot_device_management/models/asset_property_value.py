from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .timestamp import Timestamp, TimestampDict
from .value_aws_io_t_rules_api import ValueAwsIoTRulesApi, ValueAwsIoTRulesApiDict


class AssetPropertyValue(SdkBaseModel):
    """An asset property value entry containing the following information."""

    value: ValueAwsIoTRulesApi
    timestamp: Timestamp
    quality: Optional[str] = UNSET


class AssetPropertyValueDict(TypedDict):
    value: ValueAwsIoTRulesApiDict
    timestamp: TimestampDict
    quality: NotRequired[str]
