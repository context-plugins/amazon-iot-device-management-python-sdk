from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonOperatorVariantQlcdnb(str, Enum):
    """<p>The operator that relates the thing measured (<code>metric</code>) to the criteria (containing a
    <code>value</code> or <code>statisticalThreshold</code>). Valid operators include:</p> <ul> <li> <p>
    <code>string-list</code>: <code>in-set</code> and <code>not-in-set</code> </p> </li> <li> <p>
    <code>number-list</code>: <code>in-set</code> and <code>not-in-set</code> </p> </li> <li> <p>
    <code>ip-address-list</code>: <code>in-cidr-set</code> and <code>not-in-cidr-set</code> </p> </li> <li> <p>
    <code>number</code>: <code>less-than</code>, <code>less-than-equals</code>, <code>greater-than</code>, and
    <code>greater-than-equals</code> </p> </li> </ul>"""

    LESS_THAN = "less-than"
    LESS_THAN_EQUALS = "less-than-equals"
    GREATER_THAN = "greater-than"
    GREATER_THAN_EQUALS = "greater-than-equals"
    IN_CIDR_SET = "in-cidr-set"
    NOT_IN_CIDR_SET = "not-in-cidr-set"
    IN_PORT_SET = "in-port-set"
    NOT_IN_PORT_SET = "not-in-port-set"
    IN_SET = "in-set"
    NOT_IN_SET = "not-in-set"

    __str__ = str.__str__


ComparisonOperatorVariantQlcdnbOrStr: TypeAlias = Annotated[
    ComparisonOperatorVariantQlcdnb | str, open_enum_validator(ComparisonOperatorVariantQlcdnb)
]
