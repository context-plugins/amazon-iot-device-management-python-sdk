from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

ListTargetsForPolicyErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _ListTargetsForPolicyError:
    def map(self, status_code: int, content: bytes) -> ListTargetsForPolicyErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484 | 485 | 486:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


list_targets_for_policy_error_mapper: Final[ErrorMapper[ListTargetsForPolicyErrorBody]] = _ListTargetsForPolicyError()
