from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DomainConfigurationStatusDescribeDomainConfigurationResponse(str, Enum):
    """A Boolean value that specifies the current state of the domain configuration."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


DomainConfigurationStatusDescribeDomainConfigurationResponseOrStr: TypeAlias = Annotated[
    DomainConfigurationStatusDescribeDomainConfigurationResponse | str,
    open_enum_validator(DomainConfigurationStatusDescribeDomainConfigurationResponse),
]
