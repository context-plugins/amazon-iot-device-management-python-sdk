<!-- Generated file — do not edit; regenerated with the SDK. -->

# Mitigationactions — operations

Accessor: `client.mitigationactions` · Source: `amazon_iot_device_management/apis/mitigationactions.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.mitigationactions.create_mitigation_action

- **Route**: `POST /mitigationactions/actions/{actionName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_mitigation_action(action_name: str, body: MitigationactionsActionsRequest | MitigationactionsActionsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `action_name`, `body`
- **Params**: `action_name` — path `actionName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreateMitigationActionResponse`
- **Returns (raw)**: `ApiResult[CreateMitigationActionResponse, CreateMitigationActionErrorBody]`
- **Error**: `CreateMitigationActionErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MitigationactionsActionsRequest` | `amazon_iot_device_management/models/mitigationactions_actions_request.py` |
| `MitigationactionsActionsRequestDict` | `amazon_iot_device_management/models/mitigationactions_actions_request.py` |
| `CreateMitigationActionResponse` | `amazon_iot_device_management/models/create_mitigation_action_response.py` |
| `CreateMitigationActionErrorBody` | `amazon_iot_device_management/errors/create_mitigation_action_error.py` |

### client.mitigationactions.delete_mitigation_action

- **Route**: `DELETE /mitigationactions/actions/{actionName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_mitigation_action(action_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `action_name`
- **Params**: `action_name` — path `actionName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteMitigationActionErrorBody]`
- **Error**: `DeleteMitigationActionErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteMitigationActionErrorBody` | `amazon_iot_device_management/errors/delete_mitigation_action_error.py` |

### client.mitigationactions.describe_mitigation_action

- **Route**: `GET /mitigationactions/actions/{actionName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_mitigation_action(action_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `action_name`
- **Params**: `action_name` — path `actionName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeMitigationActionResponse`
- **Returns (raw)**: `ApiResult[DescribeMitigationActionResponse, DescribeMitigationActionErrorBody]`
- **Error**: `DescribeMitigationActionErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeMitigationActionResponse` | `amazon_iot_device_management/models/describe_mitigation_action_response.py` |
| `DescribeMitigationActionErrorBody` | `amazon_iot_device_management/errors/describe_mitigation_action_error.py` |

### client.mitigationactions.list_mitigation_actions

- **Route**: `GET /mitigationactions/actions`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_mitigation_actions(*, action_type: MitigationActionTypeOrStr | None = None, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `action_type` — query `actionType` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListMitigationActionsResponse`
- **Returns (raw)**: `ApiResult[ListMitigationActionsResponse, ListMitigationActionsErrorBody]`
- **Error**: `ListMitigationActionsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MitigationActionTypeOrStr` | `amazon_iot_device_management/models/enums/mitigation_action_type.py` |
| `ListMitigationActionsResponse` | `amazon_iot_device_management/models/list_mitigation_actions_response.py` |
| `ListMitigationActionsErrorBody` | `amazon_iot_device_management/errors/list_mitigation_actions_error.py` |

### client.mitigationactions.update_mitigation_action

- **Route**: `PATCH /mitigationactions/actions/{actionName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_mitigation_action(action_name: str, body: MitigationactionsActionsRequestUpdateMitigationAction | MitigationactionsActionsRequestUpdateMitigationActionDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `action_name`, `body`
- **Params**: `action_name` — path `actionName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `UpdateMitigationActionResponse`
- **Returns (raw)**: `ApiResult[UpdateMitigationActionResponse, UpdateMitigationActionErrorBody]`
- **Error**: `UpdateMitigationActionErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MitigationactionsActionsRequestUpdateMitigationAction` | `amazon_iot_device_management/models/mitigationactions_actions_request_update_mitigation_action.py` |
| `MitigationactionsActionsRequestUpdateMitigationActionDict` | `amazon_iot_device_management/models/mitigationactions_actions_request_update_mitigation_action.py` |
| `UpdateMitigationActionResponse` | `amazon_iot_device_management/models/update_mitigation_action_response.py` |
| `UpdateMitigationActionErrorBody` | `amazon_iot_device_management/errors/update_mitigation_action_error.py` |

