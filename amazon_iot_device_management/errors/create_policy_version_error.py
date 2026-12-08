from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

CreatePolicyVersionErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _CreatePolicyVersionError:
    def map(self, status_code: int, content: bytes) -> CreatePolicyVersionErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484 | 485 | 486 | 487:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


create_policy_version_error_mapper: Final[ErrorMapper[CreatePolicyVersionErrorBody]] = _CreatePolicyVersionError()
