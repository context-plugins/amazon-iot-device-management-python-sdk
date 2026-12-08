from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .resource_identifier import ResourceIdentifier, ResourceIdentifierDict


class AuditSuppressionsDescribeRequest(SdkBaseModel):
    check_name: str = Field(alias="checkName")
    """An audit check name. Checks must be enabled for your account. (Use <code>DescribeAccountAuditConfiguration</code>
    to see the list of all checks, including those that are enabled or use <code>UpdateAccountAuditConfiguration</code>
    to select which checks are enabled.)"""

    resource_identifier: ResourceIdentifier = Field(alias="resourceIdentifier")
    """Information that identifies the noncompliant resource."""


class AuditSuppressionsDescribeRequestDict(TypedDict):
    check_name: str
    resource_identifier: ResourceIdentifierDict
