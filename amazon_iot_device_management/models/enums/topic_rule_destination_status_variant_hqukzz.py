from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TopicRuleDestinationStatusVariantHqukzz(str, Enum):
    """<p>The status of the topic rule destination. Valid values are:</p> <dl> <dt>IN_PROGRESS</dt> <dd> <p>A topic rule
    destination was created but has not been confirmed. You can set <code>status</code> to <code>IN_PROGRESS</code> by
    calling <code>UpdateTopicRuleDestination</code>. Calling <code>UpdateTopicRuleDestination</code> causes a new
    confirmation challenge to be sent to your confirmation endpoint.</p> </dd> <dt>ENABLED</dt> <dd> <p>Confirmation was
    completed, and traffic to this destination is allowed. You can set <code>status</code> to <code>DISABLED</code> by
    calling <code>UpdateTopicRuleDestination</code>.</p> </dd> <dt>DISABLED</dt> <dd> <p>Confirmation was completed, and
    traffic to this destination is not allowed. You can set <code>status</code> to <code>ENABLED</code> by calling
    <code>UpdateTopicRuleDestination</code>.</p> </dd> <dt>ERROR</dt> <dd> <p>Confirmation could not be completed, for
    example if the confirmation timed out. You can call <code>GetTopicRuleDestination</code> for details about the
    error. You can set <code>status</code> to <code>IN_PROGRESS</code> by calling
    <code>UpdateTopicRuleDestination</code>. Calling <code>UpdateTopicRuleDestination</code> causes a new confirmation
    challenge to be sent to your confirmation endpoint.</p> </dd> </dl>"""

    ENABLED = "ENABLED"
    IN_PROGRESS = "IN_PROGRESS"
    DISABLED = "DISABLED"
    ERROR = "ERROR"
    DELETING = "DELETING"

    __str__ = str.__str__


TopicRuleDestinationStatusVariantHqukzzOrStr: TypeAlias = Annotated[
    TopicRuleDestinationStatusVariantHqukzz | str, open_enum_validator(TopicRuleDestinationStatusVariantHqukzz)
]
