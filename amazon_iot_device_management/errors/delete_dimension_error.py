from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DeleteDimensionErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _DeleteDimensionError:
    def map(self, status_code: int, content: bytes) -> DeleteDimensionErrorBody:
        match status_code:
            case 480 | 481 | 482:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


delete_dimension_error_mapper: Final[ErrorMapper[DeleteDimensionErrorBody]] = _DeleteDimensionError()
