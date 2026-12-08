<!-- Generated file — do not edit; regenerated with the SDK. -->

# RoleAliases — operations

Accessor: `client.role_aliases` · Source: `amazon_iot_device_management/apis/role_aliases.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.role_aliases.create_role_alias

- **Route**: `POST /role-aliases/{roleAlias}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_role_alias(role_alias: str, body: RoleAliasesRequest | RoleAliasesRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `role_alias`, `body`
- **Params**: `role_alias` — path `roleAlias` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreateRoleAliasResponse`
- **Returns (raw)**: `ApiResult[CreateRoleAliasResponse, CreateRoleAliasErrorBody]`
- **Error**: `CreateRoleAliasErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RoleAliasesRequest` | `amazon_iot_device_management/models/role_aliases_request.py` |
| `RoleAliasesRequestDict` | `amazon_iot_device_management/models/role_aliases_request.py` |
| `CreateRoleAliasResponse` | `amazon_iot_device_management/models/create_role_alias_response.py` |
| `CreateRoleAliasErrorBody` | `amazon_iot_device_management/errors/create_role_alias_error.py` |

### client.role_aliases.delete_role_alias

- **Route**: `DELETE /role-aliases/{roleAlias}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_role_alias(role_alias: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `role_alias`
- **Params**: `role_alias` — path `roleAlias` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteRoleAliasErrorBody]`
- **Error**: `DeleteRoleAliasErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRoleAliasErrorBody` | `amazon_iot_device_management/errors/delete_role_alias_error.py` |

### client.role_aliases.describe_role_alias

- **Route**: `GET /role-aliases/{roleAlias}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_role_alias(role_alias: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `role_alias`
- **Params**: `role_alias` — path `roleAlias` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeRoleAliasResponse`
- **Returns (raw)**: `ApiResult[DescribeRoleAliasResponse, DescribeRoleAliasErrorBody]`
- **Error**: `DescribeRoleAliasErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeRoleAliasResponse` | `amazon_iot_device_management/models/describe_role_alias_response.py` |
| `DescribeRoleAliasErrorBody` | `amazon_iot_device_management/errors/describe_role_alias_error.py` |

### client.role_aliases.list_role_aliases

- **Route**: `GET /role-aliases`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_role_aliases(*, page_size: int | None = None, marker: str | None = None, is_ascending_order: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page_size` — query `pageSize` · `marker` — query · `is_ascending_order` — query `isAscendingOrder` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListRoleAliasesResponse`
- **Returns (raw)**: `ApiResult[ListRoleAliasesResponse, ListRoleAliasesErrorBody]`
- **Error**: `ListRoleAliasesErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRoleAliasesResponse` | `amazon_iot_device_management/models/list_role_aliases_response.py` |
| `ListRoleAliasesErrorBody` | `amazon_iot_device_management/errors/list_role_aliases_error.py` |

### client.role_aliases.update_role_alias

- **Route**: `PUT /role-aliases/{roleAlias}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_role_alias(role_alias: str, body: RoleAliasesRequestUpdateRoleAlias | RoleAliasesRequestUpdateRoleAliasDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `role_alias`, `body`
- **Params**: `role_alias` — path `roleAlias` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `UpdateRoleAliasResponse`
- **Returns (raw)**: `ApiResult[UpdateRoleAliasResponse, UpdateRoleAliasErrorBody]`
- **Error**: `UpdateRoleAliasErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RoleAliasesRequestUpdateRoleAlias` | `amazon_iot_device_management/models/role_aliases_request_update_role_alias.py` |
| `RoleAliasesRequestUpdateRoleAliasDict` | `amazon_iot_device_management/models/role_aliases_request_update_role_alias.py` |
| `UpdateRoleAliasResponse` | `amazon_iot_device_management/models/update_role_alias_response.py` |
| `UpdateRoleAliasErrorBody` | `amazon_iot_device_management/errors/update_role_alias_error.py` |

