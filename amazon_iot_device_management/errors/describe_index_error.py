from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DescribeIndexErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _DescribeIndexError:
    def map(self, status_code: int, content: bytes) -> DescribeIndexErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484 | 485:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


describe_index_error_mapper: Final[ErrorMapper[DescribeIndexErrorBody]] = _DescribeIndexError()
