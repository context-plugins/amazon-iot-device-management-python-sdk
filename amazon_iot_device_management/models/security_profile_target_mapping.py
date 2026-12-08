from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_profile_identifier_security_profile_target_mapping import (
    SecurityProfileIdentifierSecurityProfileTargetMapping,
    SecurityProfileIdentifierSecurityProfileTargetMappingDict,
)
from .target_aws_io_t_security_profiles_for_target_api import (
    TargetAwsIoTSecurityProfilesForTargetApi,
    TargetAwsIoTSecurityProfilesForTargetApiDict,
)


class SecurityProfileTargetMapping(SdkBaseModel):
    """Information about a security profile and the target associated with it."""

    security_profile_identifier: Optional[SecurityProfileIdentifierSecurityProfileTargetMapping] = Field(
        default=UNSET, alias="securityProfileIdentifier"
    )
    target: Optional[TargetAwsIoTSecurityProfilesForTargetApi] = UNSET


class SecurityProfileTargetMappingDict(TypedDict):
    security_profile_identifier: NotRequired[SecurityProfileIdentifierSecurityProfileTargetMappingDict]
    target: NotRequired[TargetAwsIoTSecurityProfilesForTargetApiDict]
