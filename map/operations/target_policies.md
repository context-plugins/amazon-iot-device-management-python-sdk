<!-- Generated file — do not edit; regenerated with the SDK. -->

# TargetPolicies — operations

Accessor: `client.target_policies` · Source: `amazon_iot_device_management/apis/target_policies.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.target_policies.attach_policy

- **Route**: `PUT /target-policies/{policyName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def attach_policy(policy_name: str, body: TargetPoliciesRequest | TargetPoliciesRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`, `body`
- **Params**: `policy_name` — path `policyName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AttachPolicyErrorBody]`
- **Error**: `AttachPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TargetPoliciesRequest` | `amazon_iot_device_management/models/target_policies_request.py` |
| `TargetPoliciesRequestDict` | `amazon_iot_device_management/models/target_policies_request.py` |
| `AttachPolicyErrorBody` | `amazon_iot_device_management/errors/attach_policy_error.py` |

### client.target_policies.detach_policy

- **Route**: `POST /target-policies/{policyName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def detach_policy(policy_name: str, body: TargetPoliciesRequestDetachPolicy | TargetPoliciesRequestDetachPolicyDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`, `body`
- **Params**: `policy_name` — path `policyName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetachPolicyErrorBody]`
- **Error**: `DetachPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TargetPoliciesRequestDetachPolicy` | `amazon_iot_device_management/models/target_policies_request_detach_policy.py` |
| `TargetPoliciesRequestDetachPolicyDict` | `amazon_iot_device_management/models/target_policies_request_detach_policy.py` |
| `DetachPolicyErrorBody` | `amazon_iot_device_management/errors/detach_policy_error.py` |

