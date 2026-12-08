from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

UpdateThingGroupErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _UpdateThingGroupError:
    def map(self, status_code: int, content: bytes) -> UpdateThingGroupErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


update_thing_group_error_mapper: Final[ErrorMapper[UpdateThingGroupErrorBody]] = _UpdateThingGroupError()
