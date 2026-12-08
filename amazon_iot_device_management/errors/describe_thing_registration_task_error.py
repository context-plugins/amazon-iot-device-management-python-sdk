from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DescribeThingRegistrationTaskErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _DescribeThingRegistrationTaskError:
    def map(self, status_code: int, content: bytes) -> DescribeThingRegistrationTaskErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


describe_thing_registration_task_error_mapper: Final[
    ErrorMapper[DescribeThingRegistrationTaskErrorBody]
] = _DescribeThingRegistrationTaskError()
