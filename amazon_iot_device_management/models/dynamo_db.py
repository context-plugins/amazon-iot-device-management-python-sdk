from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.dynamo_key_type_variant_cdvffn import DynamoKeyTypeVariantCdvffnOrStr
from .enums.dynamo_key_type_variant_lxtxoa import DynamoKeyTypeVariantLxtxoaOrStr


class DynamoDb(SdkBaseModel):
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


class DynamoDbDict(TypedDict):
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
