from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

SetDefaultPolicyVersionErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _SetDefaultPolicyVersionError:
    def map(self, status_code: int, content: bytes) -> SetDefaultPolicyVersionErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484 | 485:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


set_default_policy_version_error_mapper: Final[
    ErrorMapper[SetDefaultPolicyVersionErrorBody]
] = _SetDefaultPolicyVersionError()
