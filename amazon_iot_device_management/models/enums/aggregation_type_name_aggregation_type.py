from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AggregationTypeNameAggregationType(str, Enum):
    """The name of the aggregation type."""

    STATISTICS = "Statistics"
    PERCENTILES = "Percentiles"
    CARDINALITY = "Cardinality"

    __str__ = str.__str__


AggregationTypeNameAggregationTypeOrStr: TypeAlias = Annotated[
    AggregationTypeNameAggregationType | str, open_enum_validator(AggregationTypeNameAggregationType)
]
