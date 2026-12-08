from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DeleteTopicRuleDestinationErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _DeleteTopicRuleDestinationError:
    def map(self, status_code: int, content: bytes) -> DeleteTopicRuleDestinationErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


delete_topic_rule_destination_error_mapper: Final[
    ErrorMapper[DeleteTopicRuleDestinationErrorBody]
] = _DeleteTopicRuleDestinationError()
