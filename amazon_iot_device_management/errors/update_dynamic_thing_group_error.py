from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

UpdateDynamicThingGroupErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _UpdateDynamicThingGroupError:
    def map(self, status_code: int, content: bytes) -> UpdateDynamicThingGroupErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484 | 485:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


update_dynamic_thing_group_error_mapper: Final[
    ErrorMapper[UpdateDynamicThingGroupErrorBody]
] = _UpdateDynamicThingGroupError()
