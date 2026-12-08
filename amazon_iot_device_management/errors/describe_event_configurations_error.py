from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DescribeEventConfigurationsErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _DescribeEventConfigurationsError:
    def map(self, status_code: int, content: bytes) -> DescribeEventConfigurationsErrorBody:
        match status_code:
            case 480 | 481:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


describe_event_configurations_error_mapper: Final[
    ErrorMapper[DescribeEventConfigurationsErrorBody]
] = _DescribeEventConfigurationsError()
