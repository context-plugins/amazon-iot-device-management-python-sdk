from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ElasticsearchAction(SdkBaseModel):
    """<p>Describes an action that writes data to an Amazon OpenSearch Service domain.</p> <note> <p>The
    <code>Elasticsearch</code> action can only be used by existing rule actions. To create a new rule action or to
    update an existing rule action, use the <code>OpenSearch</code> rule action instead. For more information, see <a
    href="https://docs.aws.amazon.com/iot/latest/apireference/API_OpenSearchAction.html">OpenSearchAction</a>.</p>
    </note>"""

    role_arn: str = Field(alias="roleArn")
    endpoint: str
    index: str
    type_: str = Field(alias="type")
    id: str


class ElasticsearchActionDict(TypedDict):
    role_arn: str
    endpoint: str
    index: str
    type_: str
    id: str
