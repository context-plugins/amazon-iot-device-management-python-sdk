from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

ListJobTemplatesErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _ListJobTemplatesError:
    def map(self, status_code: int, content: bytes) -> ListJobTemplatesErrorBody:
        match status_code:
            case 480 | 481 | 482:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


list_job_templates_error_mapper: Final[ErrorMapper[ListJobTemplatesErrorBody]] = _ListJobTemplatesError()
