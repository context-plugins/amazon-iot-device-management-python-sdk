from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuditFrequencyScheduledAuditMetadata(str, Enum):
    """How often the scheduled audit occurs."""

    DAILY = "DAILY"
    WEEKLY = "WEEKLY"
    BIWEEKLY = "BIWEEKLY"
    MONTHLY = "MONTHLY"

    __str__ = str.__str__


AuditFrequencyScheduledAuditMetadataOrStr: TypeAlias = Annotated[
    AuditFrequencyScheduledAuditMetadata | str, open_enum_validator(AuditFrequencyScheduledAuditMetadata)
]
