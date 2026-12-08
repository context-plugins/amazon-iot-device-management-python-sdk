from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AggregationTypeName(str, Enum):
    STATISTICS = "Statistics"
    PERCENTILES = "Percentiles"
    CARDINALITY = "Cardinality"

    __str__ = str.__str__


AggregationTypeNameOrStr: TypeAlias = Annotated[AggregationTypeName | str, open_enum_validator(AggregationTypeName)]
