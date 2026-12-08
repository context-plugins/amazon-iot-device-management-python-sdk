from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DeleteThingErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _DeleteThingError:
    def map(self, status_code: int, content: bytes) -> DeleteThingErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484 | 485 | 486:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


delete_thing_error_mapper: Final[ErrorMapper[DeleteThingErrorBody]] = _DeleteThingError()
