from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TopicRuleDestinationStatus(str, Enum):
    ENABLED = "ENABLED"
    IN_PROGRESS = "IN_PROGRESS"
    DISABLED = "DISABLED"
    ERROR = "ERROR"
    DELETING = "DELETING"

    __str__ = str.__str__


TopicRuleDestinationStatusOrStr: TypeAlias = Annotated[
    TopicRuleDestinationStatus | str, open_enum_validator(TopicRuleDestinationStatus)
]
