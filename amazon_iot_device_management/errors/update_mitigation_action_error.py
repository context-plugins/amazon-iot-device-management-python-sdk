from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

UpdateMitigationActionErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _UpdateMitigationActionError:
    def map(self, status_code: int, content: bytes) -> UpdateMitigationActionErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


update_mitigation_action_error_mapper: Final[
    ErrorMapper[UpdateMitigationActionErrorBody]
] = _UpdateMitigationActionError()
