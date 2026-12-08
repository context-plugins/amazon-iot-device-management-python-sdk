from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

ListJobExecutionsForJobErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _ListJobExecutionsForJobError:
    def map(self, status_code: int, content: bytes) -> ListJobExecutionsForJobErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


list_job_executions_for_job_error_mapper: Final[
    ErrorMapper[ListJobExecutionsForJobErrorBody]
] = _ListJobExecutionsForJobError()
