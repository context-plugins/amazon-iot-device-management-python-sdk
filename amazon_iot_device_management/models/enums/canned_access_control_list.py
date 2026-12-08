from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CannedAccessControlList(str, Enum):
    PRIVATE = "private"
    PUBLIC_READ = "public-read"
    PUBLIC_READ_WRITE = "public-read-write"
    AWS_EXEC_READ = "aws-exec-read"
    AUTHENTICATED_READ = "authenticated-read"
    BUCKET_OWNER_READ = "bucket-owner-read"
    BUCKET_OWNER_FULL_CONTROL = "bucket-owner-full-control"
    LOG_DELIVERY_WRITE = "log-delivery-write"

    __str__ = str.__str__


CannedAccessControlListOrStr: TypeAlias = Annotated[
    CannedAccessControlList | str, open_enum_validator(CannedAccessControlList)
]
