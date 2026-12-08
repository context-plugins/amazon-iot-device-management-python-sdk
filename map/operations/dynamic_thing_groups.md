<!-- Generated file — do not edit; regenerated with the SDK. -->

# DynamicThingGroups — operations

Accessor: `client.dynamic_thing_groups` · Source: `amazon_iot_device_management/apis/dynamic_thing_groups.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.dynamic_thing_groups.create_dynamic_thing_group

- **Route**: `POST /dynamic-thing-groups/{thingGroupName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_dynamic_thing_group(thing_group_name: str, body: DynamicThingGroupsRequest | DynamicThingGroupsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_group_name`, `body`
- **Params**: `thing_group_name` — path `thingGroupName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreateDynamicThingGroupResponse`
- **Returns (raw)**: `ApiResult[CreateDynamicThingGroupResponse, CreateDynamicThingGroupErrorBody]`
- **Error**: `CreateDynamicThingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DynamicThingGroupsRequest` | `amazon_iot_device_management/models/dynamic_thing_groups_request.py` |
| `DynamicThingGroupsRequestDict` | `amazon_iot_device_management/models/dynamic_thing_groups_request.py` |
| `CreateDynamicThingGroupResponse` | `amazon_iot_device_management/models/create_dynamic_thing_group_response.py` |
| `CreateDynamicThingGroupErrorBody` | `amazon_iot_device_management/errors/create_dynamic_thing_group_error.py` |

### client.dynamic_thing_groups.delete_dynamic_thing_group

- **Route**: `DELETE /dynamic-thing-groups/{thingGroupName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_dynamic_thing_group(thing_group_name: str, *, expected_version: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_group_name`
- **Params**: `thing_group_name` — path `thingGroupName` · `expected_version` — query `expectedVersion` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteDynamicThingGroupErrorBody]`
- **Error**: `DeleteDynamicThingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDynamicThingGroupErrorBody` | `amazon_iot_device_management/errors/delete_dynamic_thing_group_error.py` |

### client.dynamic_thing_groups.update_dynamic_thing_group

- **Route**: `PATCH /dynamic-thing-groups/{thingGroupName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_dynamic_thing_group(thing_group_name: str, body: DynamicThingGroupsRequestUpdateDynamicThingGroup | DynamicThingGroupsRequestUpdateDynamicThingGroupDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_group_name`, `body`
- **Params**: `thing_group_name` — path `thingGroupName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `UpdateDynamicThingGroupResponse`
- **Returns (raw)**: `ApiResult[UpdateDynamicThingGroupResponse, UpdateDynamicThingGroupErrorBody]`
- **Error**: `UpdateDynamicThingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DynamicThingGroupsRequestUpdateDynamicThingGroup` | `amazon_iot_device_management/models/dynamic_thing_groups_request_update_dynamic_thing_group.py` |
| `DynamicThingGroupsRequestUpdateDynamicThingGroupDict` | `amazon_iot_device_management/models/dynamic_thing_groups_request_update_dynamic_thing_group.py` |
| `UpdateDynamicThingGroupResponse` | `amazon_iot_device_management/models/update_dynamic_thing_group_response.py` |
| `UpdateDynamicThingGroupErrorBody` | `amazon_iot_device_management/errors/update_dynamic_thing_group_error.py` |

