from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DescribeAuditMitigationActionsTaskErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _DescribeAuditMitigationActionsTaskError:
    def map(self, status_code: int, content: bytes) -> DescribeAuditMitigationActionsTaskErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


describe_audit_mitigation_actions_task_error_mapper: Final[
    ErrorMapper[DescribeAuditMitigationActionsTaskErrorBody]
] = _DescribeAuditMitigationActionsTaskError()
