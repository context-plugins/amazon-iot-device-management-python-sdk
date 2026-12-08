from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_identifier import ResourceIdentifier, ResourceIdentifierDict


class AuditSuppressionsListRequest(SdkBaseModel):
    check_name: Optional[str] = Field(default=UNSET, alias="checkName")
    """An audit check name. Checks must be enabled for your account. (Use <code>DescribeAccountAuditConfiguration</code>
    to see the list of all checks, including those that are enabled or use <code>UpdateAccountAuditConfiguration</code>
    to select which checks are enabled.)"""

    resource_identifier: Optional[ResourceIdentifier] = Field(default=UNSET, alias="resourceIdentifier")
    """Information that identifies the noncompliant resource."""

    ascending_order: Optional[bool] = Field(default=UNSET, alias="ascendingOrder")
    """Determines whether suppressions are listed in ascending order by expiration date or not. If parameter isn't
    provided, <code>ascendingOrder=true</code>."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return at one time. The default is 25."""


class AuditSuppressionsListRequestDict(TypedDict):
    check_name: NotRequired[str]
    resource_identifier: NotRequired[ResourceIdentifierDict]
    ascending_order: NotRequired[bool]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
