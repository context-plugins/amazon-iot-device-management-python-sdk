from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .resource_identifier import ResourceIdentifier, ResourceIdentifierDict


class DescribeAuditSuppressionResponse(SdkBaseModel):
    check_name: Optional[str] = Field(default=UNSET, alias="checkName")
    """An audit check name. Checks must be enabled for your account. (Use <code>DescribeAccountAuditConfiguration</code>
    to see the list of all checks, including those that are enabled or use <code>UpdateAccountAuditConfiguration</code>
    to select which checks are enabled.)"""

    resource_identifier: Optional[ResourceIdentifier] = Field(default=UNSET, alias="resourceIdentifier")
    """Information that identifies the noncompliant resource."""

    expiration_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expirationDate")
    suppress_indefinitely: Optional[bool] = Field(default=UNSET, alias="suppressIndefinitely")
    description: Optional[str] = UNSET


class DescribeAuditSuppressionResponseDict(TypedDict):
    check_name: NotRequired[str]
    resource_identifier: NotRequired[ResourceIdentifierDict]
    expiration_date: NotRequired[RFC3339DateTime]
    suppress_indefinitely: NotRequired[bool]
    description: NotRequired[str]
