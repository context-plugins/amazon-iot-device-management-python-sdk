<!-- Generated file — do not edit; regenerated with the SDK. -->

# Policies — operations

Accessor: `client.policies` · Source: `amazon_iot_device_management/apis/policies.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.policies.create_policy

- **Route**: `POST /policies/{policyName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_policy(policy_name: str, body: PoliciesRequest | PoliciesRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`, `body`
- **Params**: `policy_name` — path `policyName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreatePolicyResponse`
- **Returns (raw)**: `ApiResult[CreatePolicyResponse, CreatePolicyErrorBody]`
- **Error**: `CreatePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PoliciesRequest` | `amazon_iot_device_management/models/policies_request.py` |
| `PoliciesRequestDict` | `amazon_iot_device_management/models/policies_request.py` |
| `CreatePolicyResponse` | `amazon_iot_device_management/models/create_policy_response.py` |
| `CreatePolicyErrorBody` | `amazon_iot_device_management/errors/create_policy_error.py` |

### client.policies.create_policy_version

- **Route**: `POST /policies/{policyName}/version`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_policy_version(policy_name: str, body: PoliciesVersionRequest | PoliciesVersionRequestDict, *, set_as_default: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`, `body`
- **Params**: `policy_name` — path `policyName` · `set_as_default` — query `setAsDefault` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreatePolicyVersionResponse`
- **Returns (raw)**: `ApiResult[CreatePolicyVersionResponse, CreatePolicyVersionErrorBody]`
- **Error**: `CreatePolicyVersionErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486, 487] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PoliciesVersionRequest` | `amazon_iot_device_management/models/policies_version_request.py` |
| `PoliciesVersionRequestDict` | `amazon_iot_device_management/models/policies_version_request.py` |
| `CreatePolicyVersionResponse` | `amazon_iot_device_management/models/create_policy_version_response.py` |
| `CreatePolicyVersionErrorBody` | `amazon_iot_device_management/errors/create_policy_version_error.py` |

### client.policies.delete_policy

- **Route**: `DELETE /policies/{policyName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_policy(policy_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`
- **Params**: `policy_name` — path `policyName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeletePolicyErrorBody]`
- **Error**: `DeletePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePolicyErrorBody` | `amazon_iot_device_management/errors/delete_policy_error.py` |

### client.policies.delete_policy_version

- **Route**: `DELETE /policies/{policyName}/version/{policyVersionId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_policy_version(policy_name: str, policy_version_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`, `policy_version_id`
- **Params**: `policy_name` — path `policyName` · `policy_version_id` — path `policyVersionId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeletePolicyVersionErrorBody]`
- **Error**: `DeletePolicyVersionErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePolicyVersionErrorBody` | `amazon_iot_device_management/errors/delete_policy_version_error.py` |

### client.policies.get_policy

- **Route**: `GET /policies/{policyName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def get_policy(policy_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`
- **Params**: `policy_name` — path `policyName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `GetPolicyResponse`
- **Returns (raw)**: `ApiResult[GetPolicyResponse, GetPolicyErrorBody]`
- **Error**: `GetPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPolicyResponse` | `amazon_iot_device_management/models/get_policy_response.py` |
| `GetPolicyErrorBody` | `amazon_iot_device_management/errors/get_policy_error.py` |

### client.policies.get_policy_version

- **Route**: `GET /policies/{policyName}/version/{policyVersionId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def get_policy_version(policy_name: str, policy_version_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`, `policy_version_id`
- **Params**: `policy_name` — path `policyName` · `policy_version_id` — path `policyVersionId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `GetPolicyVersionResponse`
- **Returns (raw)**: `ApiResult[GetPolicyVersionResponse, GetPolicyVersionErrorBody]`
- **Error**: `GetPolicyVersionErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPolicyVersionResponse` | `amazon_iot_device_management/models/get_policy_version_response.py` |
| `GetPolicyVersionErrorBody` | `amazon_iot_device_management/errors/get_policy_version_error.py` |

### client.policies.list_policies

- **Route**: `GET /policies`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_policies(*, marker: str | None = None, page_size: int | None = None, is_ascending_order: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `marker` — query · `page_size` — query `pageSize` · `is_ascending_order` — query `isAscendingOrder` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListPoliciesResponse`
- **Returns (raw)**: `ApiResult[ListPoliciesResponse, ListPoliciesErrorBody]`
- **Error**: `ListPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPoliciesResponse` | `amazon_iot_device_management/models/list_policies_response.py` |
| `ListPoliciesErrorBody` | `amazon_iot_device_management/errors/list_policies_error.py` |

### client.policies.list_policy_versions

- **Route**: `GET /policies/{policyName}/version`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_policy_versions(policy_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`
- **Params**: `policy_name` — path `policyName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListPolicyVersionsResponse`
- **Returns (raw)**: `ApiResult[ListPolicyVersionsResponse, ListPolicyVersionsErrorBody]`
- **Error**: `ListPolicyVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPolicyVersionsResponse` | `amazon_iot_device_management/models/list_policy_versions_response.py` |
| `ListPolicyVersionsErrorBody` | `amazon_iot_device_management/errors/list_policy_versions_error.py` |

### client.policies.set_default_policy_version

- **Route**: `PATCH /policies/{policyName}/version/{policyVersionId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def set_default_policy_version(policy_name: str, policy_version_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`, `policy_version_id`
- **Params**: `policy_name` — path `policyName` · `policy_version_id` — path `policyVersionId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetDefaultPolicyVersionErrorBody]`
- **Error**: `SetDefaultPolicyVersionErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SetDefaultPolicyVersionErrorBody` | `amazon_iot_device_management/errors/set_default_policy_version_error.py` |

