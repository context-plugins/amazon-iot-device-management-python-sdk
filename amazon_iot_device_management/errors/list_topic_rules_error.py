from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

ListTopicRulesErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _ListTopicRulesError:
    def map(self, status_code: int, content: bytes) -> ListTopicRulesErrorBody:
        match status_code:
            case 480 | 481 | 482:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


list_topic_rules_error_mapper: Final[ErrorMapper[ListTopicRulesErrorBody]] = _ListTopicRulesError()
