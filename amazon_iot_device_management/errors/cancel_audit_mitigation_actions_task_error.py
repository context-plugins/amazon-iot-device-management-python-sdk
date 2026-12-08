from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

CancelAuditMitigationActionsTaskErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _CancelAuditMitigationActionsTaskError:
    def map(self, status_code: int, content: bytes) -> CancelAuditMitigationActionsTaskErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


cancel_audit_mitigation_actions_task_error_mapper: Final[
    ErrorMapper[CancelAuditMitigationActionsTaskErrorBody]
] = _CancelAuditMitigationActionsTaskError()
