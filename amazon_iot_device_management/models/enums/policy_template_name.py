from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PolicyTemplateName(str, Enum):
    BLANK_POLICY = "BLANK_POLICY"

    __str__ = str.__str__


PolicyTemplateNameOrStr: TypeAlias = Annotated[PolicyTemplateName | str, open_enum_validator(PolicyTemplateName)]
