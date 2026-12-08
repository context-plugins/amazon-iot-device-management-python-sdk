from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DescribeAuditSuppressionErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _DescribeAuditSuppressionError:
    def map(self, status_code: int, content: bytes) -> DescribeAuditSuppressionErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


describe_audit_suppression_error_mapper: Final[
    ErrorMapper[DescribeAuditSuppressionErrorBody]
] = _DescribeAuditSuppressionError()
