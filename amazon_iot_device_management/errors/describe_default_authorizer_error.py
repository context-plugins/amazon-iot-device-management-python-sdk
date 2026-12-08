from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DescribeDefaultAuthorizerErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _DescribeDefaultAuthorizerError:
    def map(self, status_code: int, content: bytes) -> DescribeDefaultAuthorizerErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484 | 485:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


describe_default_authorizer_error_mapper: Final[
    ErrorMapper[DescribeDefaultAuthorizerErrorBody]
] = _DescribeDefaultAuthorizerError()
