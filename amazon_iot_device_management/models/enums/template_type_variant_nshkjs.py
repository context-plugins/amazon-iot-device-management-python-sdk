from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TemplateTypeVariantNshkjs(str, Enum):
    """The type you define in a provisioning template. You can create a template with only one type. You can't change
    the template type after its creation. The default value is <code>FLEET_PROVISIONING</code>. For more information
    about provisioning template, see: <a
    href="https://docs.aws.amazon.com/iot/latest/developerguide/provision-template.html">Provisioning template</a>."""

    FLEET_PROVISIONING = "FLEET_PROVISIONING"
    JITP = "JITP"

    __str__ = str.__str__


TemplateTypeVariantNshkjsOrStr: TypeAlias = Annotated[
    TemplateTypeVariantNshkjs | str, open_enum_validator(TemplateTypeVariantNshkjs)
]
