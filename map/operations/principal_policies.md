<!-- Generated file — do not edit; regenerated with the SDK. -->

# PrincipalPolicies — operations

Accessor: `client.principal_policies` · Source: `amazon_iot_device_management/apis/principal_policies.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.principal_policies.attach_principal_policy

- **Route**: `PUT /principal-policies/{policyName}#x-amzn-iot-principal`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def attach_principal_policy(policy_name: str, x_amzn_iot_principal: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`, `x_amzn_iot_principal`
- **Params**: `policy_name` — path `policyName` · `x_amzn_iot_principal` — header `x-amzn-iot-principal` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AttachPrincipalPolicyErrorBody]`
- **Error**: `AttachPrincipalPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AttachPrincipalPolicyErrorBody` | `amazon_iot_device_management/errors/attach_principal_policy_error.py` |

### client.principal_policies.detach_principal_policy

- **Route**: `DELETE /principal-policies/{policyName}#x-amzn-iot-principal`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def detach_principal_policy(policy_name: str, x_amzn_iot_principal: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`, `x_amzn_iot_principal`
- **Params**: `policy_name` — path `policyName` · `x_amzn_iot_principal` — header `x-amzn-iot-principal` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetachPrincipalPolicyErrorBody]`
- **Error**: `DetachPrincipalPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetachPrincipalPolicyErrorBody` | `amazon_iot_device_management/errors/detach_principal_policy_error.py` |

### client.principal_policies.list_principal_policies

- **Route**: `GET /principal-policies#x-amzn-iot-principal`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_principal_policies(x_amzn_iot_principal: str, *, marker: str | None = None, page_size: int | None = None, is_ascending_order: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amzn_iot_principal`
- **Params**: `marker` — query · `page_size` — query `pageSize` · `is_ascending_order` — query `isAscendingOrder` · `x_amzn_iot_principal` — header `x-amzn-iot-principal` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListPrincipalPoliciesResponse`
- **Returns (raw)**: `ApiResult[ListPrincipalPoliciesResponse, ListPrincipalPoliciesErrorBody]`
- **Error**: `ListPrincipalPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPrincipalPoliciesResponse` | `amazon_iot_device_management/models/list_principal_policies_response.py` |
| `ListPrincipalPoliciesErrorBody` | `amazon_iot_device_management/errors/list_principal_policies_error.py` |

