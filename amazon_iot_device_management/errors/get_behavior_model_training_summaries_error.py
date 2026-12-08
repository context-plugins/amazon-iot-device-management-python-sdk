from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

GetBehaviorModelTrainingSummariesErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _GetBehaviorModelTrainingSummariesError:
    def map(self, status_code: int, content: bytes) -> GetBehaviorModelTrainingSummariesErrorBody:
        match status_code:
            case 480 | 481 | 482 | 483:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


get_behavior_model_training_summaries_error_mapper: Final[
    ErrorMapper[GetBehaviorModelTrainingSummariesErrorBody]
] = _GetBehaviorModelTrainingSummariesError()
