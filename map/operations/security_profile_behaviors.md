<!-- Generated file — do not edit; regenerated with the SDK. -->

# SecurityProfileBehaviors — operations

Accessor: `client.security_profile_behaviors` · Source: `amazon_iot_device_management/apis/security_profile_behaviors.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.security_profile_behaviors.validate_security_profile_behaviors

- **Route**: `POST /security-profile-behaviors/validate`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def validate_security_profile_behaviors(body: SecurityProfileBehaviorsValidateRequest | SecurityProfileBehaviorsValidateRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `ValidateSecurityProfileBehaviorsResponse`
- **Returns (raw)**: `ApiResult[ValidateSecurityProfileBehaviorsResponse, ValidateSecurityProfileBehaviorsErrorBody]`
- **Error**: `ValidateSecurityProfileBehaviorsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SecurityProfileBehaviorsValidateRequest` | `amazon_iot_device_management/models/security_profile_behaviors_validate_request.py` |
| `SecurityProfileBehaviorsValidateRequestDict` | `amazon_iot_device_management/models/security_profile_behaviors_validate_request.py` |
| `ValidateSecurityProfileBehaviorsResponse` | `amazon_iot_device_management/models/validate_security_profile_behaviors_response.py` |
| `ValidateSecurityProfileBehaviorsErrorBody` | `amazon_iot_device_management/errors/validate_security_profile_behaviors_error.py` |

