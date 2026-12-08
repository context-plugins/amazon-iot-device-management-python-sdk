<!-- Generated file — do not edit; regenerated with the SDK. -->

# BillingGroups — operations

Accessor: `client.billing_groups` · Source: `amazon_iot_device_management/apis/billing_groups.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.billing_groups.add_thing_to_billing_group

- **Route**: `PUT /billing-groups/addThingToBillingGroup`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def add_thing_to_billing_group(body: BillingGroupsAddThingToBillingGroupRequest | BillingGroupsAddThingToBillingGroupRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AddThingToBillingGroupErrorBody]`
- **Error**: `AddThingToBillingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BillingGroupsAddThingToBillingGroupRequest` | `amazon_iot_device_management/models/billing_groups_add_thing_to_billing_group_request.py` |
| `BillingGroupsAddThingToBillingGroupRequestDict` | `amazon_iot_device_management/models/billing_groups_add_thing_to_billing_group_request.py` |
| `AddThingToBillingGroupErrorBody` | `amazon_iot_device_management/errors/add_thing_to_billing_group_error.py` |

### client.billing_groups.create_billing_group

- **Route**: `POST /billing-groups/{billingGroupName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_billing_group(billing_group_name: str, body: BillingGroupsRequest | BillingGroupsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `billing_group_name`, `body`
- **Params**: `billing_group_name` — path `billingGroupName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreateBillingGroupResponse`
- **Returns (raw)**: `ApiResult[CreateBillingGroupResponse, CreateBillingGroupErrorBody]`
- **Error**: `CreateBillingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BillingGroupsRequest` | `amazon_iot_device_management/models/billing_groups_request.py` |
| `BillingGroupsRequestDict` | `amazon_iot_device_management/models/billing_groups_request.py` |
| `CreateBillingGroupResponse` | `amazon_iot_device_management/models/create_billing_group_response.py` |
| `CreateBillingGroupErrorBody` | `amazon_iot_device_management/errors/create_billing_group_error.py` |

### client.billing_groups.delete_billing_group

- **Route**: `DELETE /billing-groups/{billingGroupName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_billing_group(billing_group_name: str, *, expected_version: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `billing_group_name`
- **Params**: `billing_group_name` — path `billingGroupName` · `expected_version` — query `expectedVersion` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteBillingGroupErrorBody]`
- **Error**: `DeleteBillingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteBillingGroupErrorBody` | `amazon_iot_device_management/errors/delete_billing_group_error.py` |

### client.billing_groups.describe_billing_group

- **Route**: `GET /billing-groups/{billingGroupName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_billing_group(billing_group_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `billing_group_name`
- **Params**: `billing_group_name` — path `billingGroupName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeBillingGroupResponse`
- **Returns (raw)**: `ApiResult[DescribeBillingGroupResponse, DescribeBillingGroupErrorBody]`
- **Error**: `DescribeBillingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeBillingGroupResponse` | `amazon_iot_device_management/models/describe_billing_group_response.py` |
| `DescribeBillingGroupErrorBody` | `amazon_iot_device_management/errors/describe_billing_group_error.py` |

### client.billing_groups.list_billing_groups

- **Route**: `GET /billing-groups`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_billing_groups(*, next_token: str | None = None, max_results: int | None = None, name_prefix_filter: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `name_prefix_filter` — query `namePrefixFilter` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListBillingGroupsResponse`
- **Returns (raw)**: `ApiResult[ListBillingGroupsResponse, ListBillingGroupsErrorBody]`
- **Error**: `ListBillingGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListBillingGroupsResponse` | `amazon_iot_device_management/models/list_billing_groups_response.py` |
| `ListBillingGroupsErrorBody` | `amazon_iot_device_management/errors/list_billing_groups_error.py` |

### client.billing_groups.list_things_in_billing_group

- **Route**: `GET /billing-groups/{billingGroupName}/things`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_things_in_billing_group(billing_group_name: str, *, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `billing_group_name`
- **Params**: `billing_group_name` — path `billingGroupName` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListThingsInBillingGroupResponse`
- **Returns (raw)**: `ApiResult[ListThingsInBillingGroupResponse, ListThingsInBillingGroupErrorBody]`
- **Error**: `ListThingsInBillingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListThingsInBillingGroupResponse` | `amazon_iot_device_management/models/list_things_in_billing_group_response.py` |
| `ListThingsInBillingGroupErrorBody` | `amazon_iot_device_management/errors/list_things_in_billing_group_error.py` |

### client.billing_groups.remove_thing_from_billing_group

- **Route**: `PUT /billing-groups/removeThingFromBillingGroup`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def remove_thing_from_billing_group(body: BillingGroupsRemoveThingFromBillingGroupRequest | BillingGroupsRemoveThingFromBillingGroupRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RemoveThingFromBillingGroupErrorBody]`
- **Error**: `RemoveThingFromBillingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BillingGroupsRemoveThingFromBillingGroupRequest` | `amazon_iot_device_management/models/billing_groups_remove_thing_from_billing_group_request.py` |
| `BillingGroupsRemoveThingFromBillingGroupRequestDict` | `amazon_iot_device_management/models/billing_groups_remove_thing_from_billing_group_request.py` |
| `RemoveThingFromBillingGroupErrorBody` | `amazon_iot_device_management/errors/remove_thing_from_billing_group_error.py` |

### client.billing_groups.update_billing_group

- **Route**: `PATCH /billing-groups/{billingGroupName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_billing_group(billing_group_name: str, body: BillingGroupsRequestUpdateBillingGroup | BillingGroupsRequestUpdateBillingGroupDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `billing_group_name`, `body`
- **Params**: `billing_group_name` — path `billingGroupName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `UpdateBillingGroupResponse`
- **Returns (raw)**: `ApiResult[UpdateBillingGroupResponse, UpdateBillingGroupErrorBody]`
- **Error**: `UpdateBillingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BillingGroupsRequestUpdateBillingGroup` | `amazon_iot_device_management/models/billing_groups_request_update_billing_group.py` |
| `BillingGroupsRequestUpdateBillingGroupDict` | `amazon_iot_device_management/models/billing_groups_request_update_billing_group.py` |
| `UpdateBillingGroupResponse` | `amazon_iot_device_management/models/update_billing_group_response.py` |
| `UpdateBillingGroupErrorBody` | `amazon_iot_device_management/errors/update_billing_group_error.py` |

