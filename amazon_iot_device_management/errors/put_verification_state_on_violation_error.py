from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

PutVerificationStateOnViolationErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _PutVerificationStateOnViolationError:
    def map(self, status_code: int, content: bytes) -> PutVerificationStateOnViolationErrorBody:
        match status_code:
            case 480 | 481 | 482:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


put_verification_state_on_violation_error_mapper: Final[
    ErrorMapper[PutVerificationStateOnViolationErrorBody]
] = _PutVerificationStateOnViolationError()
