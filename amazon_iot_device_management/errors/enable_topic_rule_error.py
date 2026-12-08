from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

EnableTopicRuleErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _EnableTopicRuleError:
    def map(self, status_code: int, content: bytes) -> EnableTopicRuleErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


enable_topic_rule_error_mapper: Final[ErrorMapper[EnableTopicRuleErrorBody]] = _EnableTopicRuleError()
