from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CustomMetricTypeVariantOqswtb(str, Enum):
    """<p> The type of the custom metric. </p> <important> <p>The type <code>number</code> only takes a single metric
    value as an input, but while submitting the metrics value in the DeviceMetrics report, it must be passed as an array
    with a single value.</p> </important>"""

    STRING_LIST = "string-list"
    IP_ADDRESS_LIST = "ip-address-list"
    NUMBER_LIST = "number-list"
    NUMBER = "number"

    __str__ = str.__str__


CustomMetricTypeVariantOqswtbOrStr: TypeAlias = Annotated[
    CustomMetricTypeVariantOqswtb | str, open_enum_validator(CustomMetricTypeVariantOqswtb)
]
