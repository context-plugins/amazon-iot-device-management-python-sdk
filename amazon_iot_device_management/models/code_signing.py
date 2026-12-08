from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_code_signing_code_signing import CustomCodeSigningCodeSigning, CustomCodeSigningCodeSigningDict
from .start_signing_job_parameter_code_signing import (
    StartSigningJobParameterCodeSigning,
    StartSigningJobParameterCodeSigningDict,
)


class CodeSigning(SdkBaseModel):
    """Describes the method to use when code signing a file."""

    aws_signer_job_id: Optional[str] = Field(default=UNSET, alias="awsSignerJobId")
    start_signing_job_parameter: Optional[StartSigningJobParameterCodeSigning] = Field(
        default=UNSET, alias="startSigningJobParameter"
    )
    custom_code_signing: Optional[CustomCodeSigningCodeSigning] = Field(default=UNSET, alias="customCodeSigning")


class CodeSigningDict(TypedDict):
    aws_signer_job_id: NotRequired[str]
    start_signing_job_parameter: NotRequired[StartSigningJobParameterCodeSigningDict]
    custom_code_signing: NotRequired[CustomCodeSigningCodeSigningDict]
