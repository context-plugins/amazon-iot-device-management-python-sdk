from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

CreateTopicRuleDestinationErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _CreateTopicRuleDestinationError:
    def map(self, status_code: int, content: bytes) -> CreateTopicRuleDestinationErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483 | 484:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


create_topic_rule_destination_error_mapper: Final[
    ErrorMapper[CreateTopicRuleDestinationErrorBody]
] = _CreateTopicRuleDestinationError()
