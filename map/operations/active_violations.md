<!-- Generated file — do not edit; regenerated with the SDK. -->

# ActiveViolations — operations

Accessor: `client.active_violations` · Source: `amazon_iot_device_management/apis/active_violations.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.active_violations.list_active_violations

- **Route**: `GET /active-violations`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_active_violations(*, thing_name: str | None = None, security_profile_name: str | None = None, behavior_criteria_type: BehaviorCriteriaTypeOrStr | None = None, list_suppressed_alerts: bool | None = None, verification_state: VerificationStateOrStr | None = None, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `thing_name` — query `thingName` · `security_profile_name` — query `securityProfileName` · `behavior_criteria_type` — query `behaviorCriteriaType` · `list_suppressed_alerts` — query `listSuppressedAlerts` · `verification_state` — query `verificationState` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListActiveViolationsResponse`
- **Returns (raw)**: `ApiResult[ListActiveViolationsResponse, ListActiveViolationsErrorBody]`
- **Error**: `ListActiveViolationsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BehaviorCriteriaTypeOrStr` | `amazon_iot_device_management/models/enums/behavior_criteria_type.py` |
| `VerificationStateOrStr` | `amazon_iot_device_management/models/enums/verification_state.py` |
| `ListActiveViolationsResponse` | `amazon_iot_device_management/models/list_active_violations_response.py` |
| `ListActiveViolationsErrorBody` | `amazon_iot_device_management/errors/list_active_violations_error.py` |

