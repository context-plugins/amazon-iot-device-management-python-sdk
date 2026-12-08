from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .additional_info import AdditionalInfo, AdditionalInfoDict
from .enums.resource_type_non_compliant_resource import ResourceTypeNonCompliantResourceOrStr
from .resource_identifier_variant_xkyjps import ResourceIdentifierVariantXkyjps, ResourceIdentifierVariantXkyjpsDict


class NonCompliantResource(SdkBaseModel):
    """Information about the resource that was noncompliant with the audit check."""

    resource_type: Optional[ResourceTypeNonCompliantResourceOrStr] = Field(default=UNSET, alias="resourceType")
    resource_identifier: Optional[ResourceIdentifierVariantXkyjps] = Field(default=UNSET, alias="resourceIdentifier")
    additional_info: Optional[AdditionalInfo] = Field(default=UNSET, alias="additionalInfo")


class NonCompliantResourceDict(TypedDict):
    resource_type: NotRequired[ResourceTypeNonCompliantResourceOrStr]
    resource_identifier: NotRequired[ResourceIdentifierVariantXkyjpsDict]
    additional_info: NotRequired[AdditionalInfoDict]
