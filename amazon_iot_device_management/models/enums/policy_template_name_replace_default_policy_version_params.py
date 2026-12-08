from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PolicyTemplateNameReplaceDefaultPolicyVersionParams(str, Enum):
    """The name of the template to be applied. The only supported value is <code>BLANK_POLICY</code>."""

    BLANK_POLICY = "BLANK_POLICY"

    __str__ = str.__str__


PolicyTemplateNameReplaceDefaultPolicyVersionParamsOrStr: TypeAlias = Annotated[
    PolicyTemplateNameReplaceDefaultPolicyVersionParams | str,
    open_enum_validator(PolicyTemplateNameReplaceDefaultPolicyVersionParams),
]
