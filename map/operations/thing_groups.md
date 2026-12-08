<!-- Generated file — do not edit; regenerated with the SDK. -->

# ThingGroups — operations

Accessor: `client.thing_groups` · Source: `amazon_iot_device_management/apis/thing_groups.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.thing_groups.add_thing_to_thing_group

- **Route**: `PUT /thing-groups/addThingToThingGroup`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def add_thing_to_thing_group(body: ThingGroupsAddThingToThingGroupRequest | ThingGroupsAddThingToThingGroupRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AddThingToThingGroupErrorBody]`
- **Error**: `AddThingToThingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingGroupsAddThingToThingGroupRequest` | `amazon_iot_device_management/models/thing_groups_add_thing_to_thing_group_request.py` |
| `ThingGroupsAddThingToThingGroupRequestDict` | `amazon_iot_device_management/models/thing_groups_add_thing_to_thing_group_request.py` |
| `AddThingToThingGroupErrorBody` | `amazon_iot_device_management/errors/add_thing_to_thing_group_error.py` |

### client.thing_groups.create_thing_group

- **Route**: `POST /thing-groups/{thingGroupName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_thing_group(thing_group_name: str, body: ThingGroupsRequest | ThingGroupsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_group_name`, `body`
- **Params**: `thing_group_name` — path `thingGroupName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreateThingGroupResponse`
- **Returns (raw)**: `ApiResult[CreateThingGroupResponse, CreateThingGroupErrorBody]`
- **Error**: `CreateThingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingGroupsRequest` | `amazon_iot_device_management/models/thing_groups_request.py` |
| `ThingGroupsRequestDict` | `amazon_iot_device_management/models/thing_groups_request.py` |
| `CreateThingGroupResponse` | `amazon_iot_device_management/models/create_thing_group_response.py` |
| `CreateThingGroupErrorBody` | `amazon_iot_device_management/errors/create_thing_group_error.py` |

### client.thing_groups.delete_thing_group

- **Route**: `DELETE /thing-groups/{thingGroupName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_thing_group(thing_group_name: str, *, expected_version: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_group_name`
- **Params**: `thing_group_name` — path `thingGroupName` · `expected_version` — query `expectedVersion` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteThingGroupErrorBody]`
- **Error**: `DeleteThingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteThingGroupErrorBody` | `amazon_iot_device_management/errors/delete_thing_group_error.py` |

### client.thing_groups.describe_thing_group

- **Route**: `GET /thing-groups/{thingGroupName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_thing_group(thing_group_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_group_name`
- **Params**: `thing_group_name` — path `thingGroupName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeThingGroupResponse`
- **Returns (raw)**: `ApiResult[DescribeThingGroupResponse, DescribeThingGroupErrorBody]`
- **Error**: `DescribeThingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeThingGroupResponse` | `amazon_iot_device_management/models/describe_thing_group_response.py` |
| `DescribeThingGroupErrorBody` | `amazon_iot_device_management/errors/describe_thing_group_error.py` |

### client.thing_groups.list_thing_groups

- **Route**: `GET /thing-groups`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_thing_groups(*, next_token: str | None = None, max_results: int | None = None, parent_group: str | None = None, name_prefix_filter: str | None = None, recursive: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `parent_group` — query `parentGroup` · `name_prefix_filter` — query `namePrefixFilter` · `recursive` — query · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListThingGroupsResponse`
- **Returns (raw)**: `ApiResult[ListThingGroupsResponse, ListThingGroupsErrorBody]`
- **Error**: `ListThingGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListThingGroupsResponse` | `amazon_iot_device_management/models/list_thing_groups_response.py` |
| `ListThingGroupsErrorBody` | `amazon_iot_device_management/errors/list_thing_groups_error.py` |

### client.thing_groups.list_things_in_thing_group

- **Route**: `GET /thing-groups/{thingGroupName}/things`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_things_in_thing_group(thing_group_name: str, *, recursive: bool | None = None, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_group_name`
- **Params**: `thing_group_name` — path `thingGroupName` · `recursive` — query · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListThingsInThingGroupResponse`
- **Returns (raw)**: `ApiResult[ListThingsInThingGroupResponse, ListThingsInThingGroupErrorBody]`
- **Error**: `ListThingsInThingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListThingsInThingGroupResponse` | `amazon_iot_device_management/models/list_things_in_thing_group_response.py` |
| `ListThingsInThingGroupErrorBody` | `amazon_iot_device_management/errors/list_things_in_thing_group_error.py` |

### client.thing_groups.remove_thing_from_thing_group

- **Route**: `PUT /thing-groups/removeThingFromThingGroup`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def remove_thing_from_thing_group(body: ThingGroupsRemoveThingFromThingGroupRequest | ThingGroupsRemoveThingFromThingGroupRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RemoveThingFromThingGroupErrorBody]`
- **Error**: `RemoveThingFromThingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingGroupsRemoveThingFromThingGroupRequest` | `amazon_iot_device_management/models/thing_groups_remove_thing_from_thing_group_request.py` |
| `ThingGroupsRemoveThingFromThingGroupRequestDict` | `amazon_iot_device_management/models/thing_groups_remove_thing_from_thing_group_request.py` |
| `RemoveThingFromThingGroupErrorBody` | `amazon_iot_device_management/errors/remove_thing_from_thing_group_error.py` |

### client.thing_groups.update_thing_group

- **Route**: `PATCH /thing-groups/{thingGroupName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_thing_group(thing_group_name: str, body: ThingGroupsRequestUpdateThingGroup | ThingGroupsRequestUpdateThingGroupDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_group_name`, `body`
- **Params**: `thing_group_name` — path `thingGroupName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `UpdateThingGroupResponse`
- **Returns (raw)**: `ApiResult[UpdateThingGroupResponse, UpdateThingGroupErrorBody]`
- **Error**: `UpdateThingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingGroupsRequestUpdateThingGroup` | `amazon_iot_device_management/models/thing_groups_request_update_thing_group.py` |
| `ThingGroupsRequestUpdateThingGroupDict` | `amazon_iot_device_management/models/thing_groups_request_update_thing_group.py` |
| `UpdateThingGroupResponse` | `amazon_iot_device_management/models/update_thing_group_response.py` |
| `UpdateThingGroupErrorBody` | `amazon_iot_device_management/errors/update_thing_group_error.py` |

### client.thing_groups.update_thing_groups_for_thing

- **Route**: `PUT /thing-groups/updateThingGroupsForThing`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_thing_groups_for_thing(body: ThingGroupsUpdateThingGroupsForThingRequest | ThingGroupsUpdateThingGroupsForThingRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateThingGroupsForThingErrorBody]`
- **Error**: `UpdateThingGroupsForThingErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingGroupsUpdateThingGroupsForThingRequest` | `amazon_iot_device_management/models/thing_groups_update_thing_groups_for_thing_request.py` |
| `ThingGroupsUpdateThingGroupsForThingRequestDict` | `amazon_iot_device_management/models/thing_groups_update_thing_groups_for_thing_request.py` |
| `UpdateThingGroupsForThingErrorBody` | `amazon_iot_device_management/errors/update_thing_groups_for_thing_error.py` |

