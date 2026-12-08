from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DescribeAuthorizerErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _DescribeAuthorizerError:
    def map(self, status_code: int, content: bytes) -> DescribeAuthorizerErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484 | 485:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


describe_authorizer_error_mapper: Final[ErrorMapper[DescribeAuthorizerErrorBody]] = _DescribeAuthorizerError()
