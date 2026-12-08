from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DescribeCustomMetricErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _DescribeCustomMetricError:
    def map(self, status_code: int, content: bytes) -> DescribeCustomMetricErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


describe_custom_metric_error_mapper: Final[ErrorMapper[DescribeCustomMetricErrorBody]] = _DescribeCustomMetricError()
