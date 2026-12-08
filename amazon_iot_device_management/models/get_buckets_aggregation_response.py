from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bucket import Bucket, BucketDict


class GetBucketsAggregationResponse(SdkBaseModel):
    total_count: Optional[int] = Field(default=UNSET, alias="totalCount")
    buckets: Optional[list[Bucket]] = UNSET


class GetBucketsAggregationResponseDict(TypedDict):
    total_count: NotRequired[int]
    buckets: NotRequired[list[BucketDict]]
