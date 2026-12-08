from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

GetBucketsAggregationErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _GetBucketsAggregationError:
    def map(self, status_code: int, content: bytes) -> GetBucketsAggregationErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484 | 485 | 486 | 487 | 488:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


get_buckets_aggregation_error_mapper: Final[ErrorMapper[GetBucketsAggregationErrorBody]] = _GetBucketsAggregationError()
