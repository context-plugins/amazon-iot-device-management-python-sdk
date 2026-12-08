from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attributes import Attributes, AttributesDict
from .code_signing_ota_update_file import CodeSigningOtaUpdateFile, CodeSigningOtaUpdateFileDict
from .file_location_ota_update_file import FileLocationOtaUpdateFile, FileLocationOtaUpdateFileDict


class OtaUpdateFile(SdkBaseModel):
    """Describes a file to be associated with an OTA update."""

    file_name: Optional[str] = Field(default=UNSET, alias="fileName")
    file_type: Optional[int] = Field(default=UNSET, alias="fileType")
    file_version: Optional[str] = Field(default=UNSET, alias="fileVersion")
    file_location: Optional[FileLocationOtaUpdateFile] = Field(default=UNSET, alias="fileLocation")
    code_signing: Optional[CodeSigningOtaUpdateFile] = Field(default=UNSET, alias="codeSigning")
    attributes: Optional[Attributes] = UNSET


class OtaUpdateFileDict(TypedDict):
    file_name: NotRequired[str]
    file_type: NotRequired[int]
    file_version: NotRequired[str]
    file_location: NotRequired[FileLocationOtaUpdateFileDict]
    code_signing: NotRequired[CodeSigningOtaUpdateFileDict]
    attributes: NotRequired[AttributesDict]
