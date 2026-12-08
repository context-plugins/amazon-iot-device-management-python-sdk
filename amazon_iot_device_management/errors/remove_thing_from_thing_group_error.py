from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

RemoveThingFromThingGroupErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _RemoveThingFromThingGroupError:
    def map(self, status_code: int, content: bytes) -> RemoveThingFromThingGroupErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


remove_thing_from_thing_group_error_mapper: Final[
    ErrorMapper[RemoveThingFromThingGroupErrorBody]
] = _RemoveThingFromThingGroupError()
