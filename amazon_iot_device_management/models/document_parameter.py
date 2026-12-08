from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DocumentParameter(SdkBaseModel):
    """<p>A map of key-value pairs containing the patterns that need to be replaced in a managed template job document
    schema. You can use the description of each key as a guidance to specify the inputs during runtime when creating a
    job.</p> <note> <p> <code>documentParameters</code> can only be used when creating jobs from Amazon Web Services
    managed templates. This parameter can't be used with custom job templates or to create jobs from them.</p>
    </note>"""

    key: Optional[str] = UNSET
    description: Optional[str] = UNSET
    regex: Optional[str] = UNSET
    example: Optional[str] = UNSET
    optional: Optional[bool] = UNSET


class DocumentParameterDict(TypedDict):
    key: NotRequired[str]
    description: NotRequired[str]
    regex: NotRequired[str]
    example: NotRequired[str]
    optional: NotRequired[bool]
