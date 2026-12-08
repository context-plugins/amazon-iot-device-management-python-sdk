from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .additional_info import AdditionalInfo, AdditionalInfoDict
from .enums.resource_type_related_resource import ResourceTypeRelatedResourceOrStr
from .resource_identifier_variant_xkyjps import ResourceIdentifierVariantXkyjps, ResourceIdentifierVariantXkyjpsDict


class RelatedResource(SdkBaseModel):
    """Information about a related resource."""

    resource_type: Optional[ResourceTypeRelatedResourceOrStr] = Field(default=UNSET, alias="resourceType")
    resource_identifier: Optional[ResourceIdentifierVariantXkyjps] = Field(default=UNSET, alias="resourceIdentifier")
    additional_info: Optional[AdditionalInfo] = Field(default=UNSET, alias="additionalInfo")


class RelatedResourceDict(TypedDict):
    resource_type: NotRequired[ResourceTypeRelatedResourceOrStr]
    resource_identifier: NotRequired[ResourceIdentifierVariantXkyjpsDict]
    additional_info: NotRequired[AdditionalInfoDict]
