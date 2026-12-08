from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DimensionValueOperatorMetricDimension(str, Enum):
    """Defines how the <code>dimensionValues</code> of a dimension are interpreted. For example, for dimension type
    TOPIC_FILTER, the <code>IN</code> operator, a message will be counted only if its topic matches one of the topic
    filters. With <code>NOT_IN</code> operator, a message will be counted only if it doesn't match any of the topic
    filters. The operator is optional: if it's not provided (is <code>null</code>), it will be interpreted as
    <code>IN</code>."""

    IN = "IN"
    NOT_IN = "NOT_IN"

    __str__ = str.__str__


DimensionValueOperatorMetricDimensionOrStr: TypeAlias = Annotated[
    DimensionValueOperatorMetricDimension | str, open_enum_validator(DimensionValueOperatorMetricDimension)
]
