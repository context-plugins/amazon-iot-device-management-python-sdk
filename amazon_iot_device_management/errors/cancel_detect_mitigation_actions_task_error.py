from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

CancelDetectMitigationActionsTaskErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _CancelDetectMitigationActionsTaskError:
    def map(self, status_code: int, content: bytes) -> CancelDetectMitigationActionsTaskErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


cancel_detect_mitigation_actions_task_error_mapper: Final[
    ErrorMapper[CancelDetectMitigationActionsTaskErrorBody]
] = _CancelDetectMitigationActionsTaskError()
