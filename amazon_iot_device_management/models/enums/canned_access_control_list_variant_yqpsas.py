from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CannedAccessControlListVariantYqpsas(str, Enum):
    """The Amazon S3 canned ACL that controls access to the object identified by the object key. For more information,
    see <a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/acl-overview.html#canned-acl">S3 canned ACLs</a>."""

    PRIVATE = "private"
    PUBLIC_READ = "public-read"
    PUBLIC_READ_WRITE = "public-read-write"
    AWS_EXEC_READ = "aws-exec-read"
    AUTHENTICATED_READ = "authenticated-read"
    BUCKET_OWNER_READ = "bucket-owner-read"
    BUCKET_OWNER_FULL_CONTROL = "bucket-owner-full-control"
    LOG_DELIVERY_WRITE = "log-delivery-write"

    __str__ = str.__str__


CannedAccessControlListVariantYqpsasOrStr: TypeAlias = Annotated[
    CannedAccessControlListVariantYqpsas | str, open_enum_validator(CannedAccessControlListVariantYqpsas)
]
