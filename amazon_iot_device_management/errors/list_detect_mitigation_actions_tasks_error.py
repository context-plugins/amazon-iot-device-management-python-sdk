from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

ListDetectMitigationActionsTasksErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _ListDetectMitigationActionsTasksError:
    def map(self, status_code: int, content: bytes) -> ListDetectMitigationActionsTasksErrorBody:
        match status_code:
            case 480 | 481 | 482:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


list_detect_mitigation_actions_tasks_error_mapper: Final[
    ErrorMapper[ListDetectMitigationActionsTasksErrorBody]
] = _ListDetectMitigationActionsTasksError()
