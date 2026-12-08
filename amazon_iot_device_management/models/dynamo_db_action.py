from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.dynamo_key_type_variant_cdvffn import DynamoKeyTypeVariantCdvffnOrStr
from .enums.dynamo_key_type_variant_lxtxoa import DynamoKeyTypeVariantLxtxoaOrStr


class DynamoDbAction(SdkBaseModel):
    """<p>Describes an action to write to a DynamoDB table.</p> <p>The <code>tableName</code>,
    <code>hashKeyField</code>, and <code>rangeKeyField</code> values must match the values used when you created the
    table.</p> <p>The <code>hashKeyValue</code> and <code>rangeKeyvalue</code> fields use a substitution template
    syntax. These templates provide data at runtime. The syntax is as follows: ${<i>sql-expression</i>}.</p> <p>You can
    specify any valid expression in a WHERE or SELECT clause, including JSON properties, comparisons, calculations, and
    functions. For example, the following field uses the third level of the topic:</p> <p> <code>"hashKeyValue":
    "${topic(3)}"</code> </p> <p>The following field uses the timestamp:</p> <p> <code>"rangeKeyValue":
    "${timestamp()}"</code> </p>"""

    table_name: str = Field(alias="tableName")
    role_arn: str = Field(alias="roleArn")
    operation: Optional[str] = UNSET
    hash_key_field: str = Field(alias="hashKeyField")
    hash_key_value: str = Field(alias="hashKeyValue")
    hash_key_type: Optional[DynamoKeyTypeVariantLxtxoaOrStr] = Field(default=UNSET, alias="hashKeyType")
    range_key_field: Optional[str] = Field(default=UNSET, alias="rangeKeyField")
    range_key_value: Optional[str] = Field(default=UNSET, alias="rangeKeyValue")
    range_key_type: Optional[DynamoKeyTypeVariantCdvffnOrStr] = Field(default=UNSET, alias="rangeKeyType")
    payload_field: Optional[str] = Field(default=UNSET, alias="payloadField")


class DynamoDbActionDict(TypedDict):
    table_name: str
    role_arn: str
    operation: NotRequired[str]
    hash_key_field: str
    hash_key_value: str
    hash_key_type: NotRequired[DynamoKeyTypeVariantLxtxoaOrStr]
    range_key_field: NotRequired[str]
    range_key_value: NotRequired[str]
    range_key_type: NotRequired[DynamoKeyTypeVariantCdvffnOrStr]
    payload_field: NotRequired[str]
