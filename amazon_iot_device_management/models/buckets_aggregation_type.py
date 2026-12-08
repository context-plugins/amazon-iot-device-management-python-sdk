from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .terms_aggregation_buckets_aggregation_type import (
    TermsAggregationBucketsAggregationType,
    TermsAggregationBucketsAggregationTypeDict,
)


class BucketsAggregationType(SdkBaseModel):
    """The type of bucketed aggregation performed."""

    terms_aggregation: Optional[TermsAggregationBucketsAggregationType] = Field(default=UNSET, alias="termsAggregation")


class BucketsAggregationTypeDict(TypedDict):
    terms_aggregation: NotRequired[TermsAggregationBucketsAggregationTypeDict]
