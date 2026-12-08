from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DescribeSecurityProfileErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _DescribeSecurityProfileError:
    def map(self, status_code: int, content: bytes) -> DescribeSecurityProfileErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


describe_security_profile_error_mapper: Final[
    ErrorMapper[DescribeSecurityProfileErrorBody]
] = _DescribeSecurityProfileError()
