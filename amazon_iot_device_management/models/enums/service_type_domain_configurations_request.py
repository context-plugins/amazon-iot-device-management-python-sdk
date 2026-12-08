from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceTypeDomainConfigurationsRequest(str, Enum):
    """<p>The type of service delivered by the endpoint.</p> <note> <p>Amazon Web Services IoT Core currently supports
    only the <code>DATA</code> service type.</p> </note>"""

    DATA = "DATA"
    CREDENTIAL_PROVIDER = "CREDENTIAL_PROVIDER"
    JOBS = "JOBS"

    __str__ = str.__str__


ServiceTypeDomainConfigurationsRequestOrStr: TypeAlias = Annotated[
    ServiceTypeDomainConfigurationsRequest | str, open_enum_validator(ServiceTypeDomainConfigurationsRequest)
]
