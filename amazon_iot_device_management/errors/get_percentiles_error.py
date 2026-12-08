from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

GetPercentilesErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _GetPercentilesError:
    def map(self, status_code: int, content: bytes) -> GetPercentilesErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484 | 485 | 486 | 487 | 488:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


get_percentiles_error_mapper: Final[ErrorMapper[GetPercentilesErrorBody]] = _GetPercentilesError()
