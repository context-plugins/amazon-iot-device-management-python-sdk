from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DescribeDimensionErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _DescribeDimensionError:
    def map(self, status_code: int, content: bytes) -> DescribeDimensionErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


describe_dimension_error_mapper: Final[ErrorMapper[DescribeDimensionErrorBody]] = _DescribeDimensionError()
