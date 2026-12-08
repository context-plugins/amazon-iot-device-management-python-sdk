from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MessageFormatVariantHgqnrc(str, Enum):
    """(Optional) The message format of the message to publish. Accepted values are "JSON" and "RAW". The default value
    of the attribute is "RAW". SNS uses this setting to determine if the payload should be parsed and relevant
    platform-specific bits of the payload should be extracted. To read more about SNS message formats, see <a
    href="https://docs.aws.amazon.com/sns/latest/dg/json-formats.html">https://docs.aws.amazon.com/sns/latest/dg/json-formats.html</a>
    refer to their official documentation."""

    RAW = "RAW"
    JSON = "JSON"

    __str__ = str.__str__


MessageFormatVariantHgqnrcOrStr: TypeAlias = Annotated[
    MessageFormatVariantHgqnrc | str, open_enum_validator(MessageFormatVariantHgqnrc)
]
