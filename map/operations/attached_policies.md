<!-- Generated file — do not edit; regenerated with the SDK. -->

# AttachedPolicies — operations

Accessor: `client.attached_policies` · Source: `amazon_iot_device_management/apis/attached_policies.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.attached_policies.list_attached_policies

- **Route**: `POST /attached-policies/{target}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_attached_policies(target: str, *, recursive: bool | None = None, marker: str | None = None, page_size: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `target`
- **Params**: `target` — path · `recursive` — query · `marker` — query · `page_size` — query `pageSize` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListAttachedPoliciesResponse`
- **Returns (raw)**: `ApiResult[ListAttachedPoliciesResponse, ListAttachedPoliciesErrorBody]`
- **Error**: `ListAttachedPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAttachedPoliciesResponse` | `amazon_iot_device_management/models/list_attached_policies_response.py` |
| `ListAttachedPoliciesErrorBody` | `amazon_iot_device_management/errors/list_attached_policies_error.py` |

