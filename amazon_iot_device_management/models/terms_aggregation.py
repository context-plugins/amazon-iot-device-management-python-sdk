from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TermsAggregation(SdkBaseModel):
    """Performs an aggregation that will return a list of buckets. The list of buckets is a ranked list of the number of
    occurrences of an aggregation field value."""

    max_buckets: Optional[int] = Field(default=UNSET, alias="maxBuckets")


class TermsAggregationDict(TypedDict):
    max_buckets: NotRequired[int]
