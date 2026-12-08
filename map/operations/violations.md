<!-- Generated file — do not edit; regenerated with the SDK. -->

# Violations — operations

Accessor: `client.violations` · Source: `amazon_iot_device_management/apis/violations.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.violations.put_verification_state_on_violation

- **Route**: `POST /violations/verification-state/{violationId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def put_verification_state_on_violation(violation_id: str, body: ViolationsVerificationStateRequest | ViolationsVerificationStateRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `violation_id`, `body`
- **Params**: `violation_id` — path `violationId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], PutVerificationStateOnViolationErrorBody]`
- **Error**: `PutVerificationStateOnViolationErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ViolationsVerificationStateRequest` | `amazon_iot_device_management/models/violations_verification_state_request.py` |
| `ViolationsVerificationStateRequestDict` | `amazon_iot_device_management/models/violations_verification_state_request.py` |
| `PutVerificationStateOnViolationErrorBody` | `amazon_iot_device_management/errors/put_verification_state_on_violation_error.py` |

