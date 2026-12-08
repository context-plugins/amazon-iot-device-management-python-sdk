<!-- Generated file — do not edit; regenerated with the SDK. -->

# ThingTypes — operations

Accessor: `client.thing_types` · Source: `amazon_iot_device_management/apis/thing_types.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.thing_types.create_thing_type

- **Route**: `POST /thing-types/{thingTypeName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_thing_type(thing_type_name: str, body: ThingTypesRequest | ThingTypesRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_type_name`, `body`
- **Params**: `thing_type_name` — path `thingTypeName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreateThingTypeResponse`
- **Returns (raw)**: `ApiResult[CreateThingTypeResponse, CreateThingTypeErrorBody]`
- **Error**: `CreateThingTypeErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingTypesRequest` | `amazon_iot_device_management/models/thing_types_request.py` |
| `ThingTypesRequestDict` | `amazon_iot_device_management/models/thing_types_request.py` |
| `CreateThingTypeResponse` | `amazon_iot_device_management/models/create_thing_type_response.py` |
| `CreateThingTypeErrorBody` | `amazon_iot_device_management/errors/create_thing_type_error.py` |

### client.thing_types.delete_thing_type

- **Route**: `DELETE /thing-types/{thingTypeName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_thing_type(thing_type_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_type_name`
- **Params**: `thing_type_name` — path `thingTypeName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteThingTypeErrorBody]`
- **Error**: `DeleteThingTypeErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteThingTypeErrorBody` | `amazon_iot_device_management/errors/delete_thing_type_error.py` |

### client.thing_types.deprecate_thing_type

- **Route**: `POST /thing-types/{thingTypeName}/deprecate`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def deprecate_thing_type(thing_type_name: str, body: ThingTypesDeprecateRequest | ThingTypesDeprecateRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_type_name`, `body`
- **Params**: `thing_type_name` — path `thingTypeName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeprecateThingTypeErrorBody]`
- **Error**: `DeprecateThingTypeErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingTypesDeprecateRequest` | `amazon_iot_device_management/models/thing_types_deprecate_request.py` |
| `ThingTypesDeprecateRequestDict` | `amazon_iot_device_management/models/thing_types_deprecate_request.py` |
| `DeprecateThingTypeErrorBody` | `amazon_iot_device_management/errors/deprecate_thing_type_error.py` |

### client.thing_types.describe_thing_type

- **Route**: `GET /thing-types/{thingTypeName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_thing_type(thing_type_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_type_name`
- **Params**: `thing_type_name` — path `thingTypeName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeThingTypeResponse`
- **Returns (raw)**: `ApiResult[DescribeThingTypeResponse, DescribeThingTypeErrorBody]`
- **Error**: `DescribeThingTypeErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeThingTypeResponse` | `amazon_iot_device_management/models/describe_thing_type_response.py` |
| `DescribeThingTypeErrorBody` | `amazon_iot_device_management/errors/describe_thing_type_error.py` |

### client.thing_types.list_thing_types

- **Route**: `GET /thing-types`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_thing_types(*, next_token: str | None = None, max_results: int | None = None, thing_type_name: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `thing_type_name` — query `thingTypeName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListThingTypesResponse`
- **Returns (raw)**: `ApiResult[ListThingTypesResponse, ListThingTypesErrorBody]`
- **Error**: `ListThingTypesErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListThingTypesResponse` | `amazon_iot_device_management/models/list_thing_types_response.py` |
| `ListThingTypesErrorBody` | `amazon_iot_device_management/errors/list_thing_types_error.py` |

