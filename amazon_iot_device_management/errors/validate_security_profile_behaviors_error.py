from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

ValidateSecurityProfileBehaviorsErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _ValidateSecurityProfileBehaviorsError:
    def map(self, status_code: int, content: bytes) -> ValidateSecurityProfileBehaviorsErrorBody:
        match status_code:
            case 480 | 481 | 482:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


validate_security_profile_behaviors_error_mapper: Final[
    ErrorMapper[ValidateSecurityProfileBehaviorsErrorBody]
] = _ValidateSecurityProfileBehaviorsError()
