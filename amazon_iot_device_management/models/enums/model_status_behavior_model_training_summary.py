from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModelStatusBehaviorModelTrainingSummary(str, Enum):
    """The status of the behavior model."""

    PENDING_BUILD = "PENDING_BUILD"
    ACTIVE = "ACTIVE"
    EXPIRED = "EXPIRED"

    __str__ = str.__str__


ModelStatusBehaviorModelTrainingSummaryOrStr: TypeAlias = Annotated[
    ModelStatusBehaviorModelTrainingSummary | str, open_enum_validator(ModelStatusBehaviorModelTrainingSummary)
]
