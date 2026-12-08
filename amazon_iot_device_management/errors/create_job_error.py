from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

CreateJobErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _CreateJobError:
    def map(self, status_code: int, content: bytes) -> CreateJobErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484 | 485:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


create_job_error_mapper: Final[ErrorMapper[CreateJobErrorBody]] = _CreateJobError()
