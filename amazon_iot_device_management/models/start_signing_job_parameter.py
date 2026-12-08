from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination_start_signing_job_parameter import (
    DestinationStartSigningJobParameter,
    DestinationStartSigningJobParameterDict,
)
from .signing_profile_parameter_start_signing_job_parameter import (
    SigningProfileParameterStartSigningJobParameter,
    SigningProfileParameterStartSigningJobParameterDict,
)


class StartSigningJobParameter(SdkBaseModel):
    """Information required to start a signing job."""

    signing_profile_parameter: Optional[SigningProfileParameterStartSigningJobParameter] = Field(
        default=UNSET, alias="signingProfileParameter"
    )
    signing_profile_name: Optional[str] = Field(default=UNSET, alias="signingProfileName")
    destination: Optional[DestinationStartSigningJobParameter] = UNSET


class StartSigningJobParameterDict(TypedDict):
    signing_profile_parameter: NotRequired[SigningProfileParameterStartSigningJobParameterDict]
    signing_profile_name: NotRequired[str]
    destination: NotRequired[DestinationStartSigningJobParameterDict]
