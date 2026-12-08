from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TermsAggregationBucketsAggregationType(SdkBaseModel):
    max_buckets: Optional[int] = Field(default=UNSET, alias="maxBuckets")


class TermsAggregationBucketsAggregationTypeDict(TypedDict):
    max_buckets: NotRequired[int]
