<!-- Generated file — do not edit; regenerated with the SDK. -->

# V2LoggingLevel — operations

Accessor: `client.v2_logging_level` · Source: `amazon_iot_device_management/apis/v2_logging_level.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.v2_logging_level.delete_v2_logging_level

- **Route**: `DELETE /v2LoggingLevel#targetType&targetName`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_v2_logging_level(target_type: LogTargetTypeOrStr, target_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `target_type`, `target_name`
- **Params**: `target_type` — query `targetType` · `target_name` — query `targetName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteV2LoggingLevelErrorBody]`
- **Error**: `DeleteV2LoggingLevelErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LogTargetTypeOrStr` | `amazon_iot_device_management/models/enums/log_target_type.py` |
| `DeleteV2LoggingLevelErrorBody` | `amazon_iot_device_management/errors/delete_v2_logging_level_error.py` |

### client.v2_logging_level.list_v2_logging_levels

- **Route**: `GET /v2LoggingLevel`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_v2_logging_levels(*, target_type: LogTargetTypeOrStr | None = None, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `target_type` — query `targetType` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListV2LoggingLevelsResponse`
- **Returns (raw)**: `ApiResult[ListV2LoggingLevelsResponse, ListV2LoggingLevelsErrorBody]`
- **Error**: `ListV2LoggingLevelsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LogTargetTypeOrStr` | `amazon_iot_device_management/models/enums/log_target_type.py` |
| `ListV2LoggingLevelsResponse` | `amazon_iot_device_management/models/list_v2_logging_levels_response.py` |
| `ListV2LoggingLevelsErrorBody` | `amazon_iot_device_management/errors/list_v2_logging_levels_error.py` |

### client.v2_logging_level.set_v2_logging_level

- **Route**: `POST /v2LoggingLevel`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def set_v2_logging_level(body: V2LoggingLevelRequest | V2LoggingLevelRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetV2LoggingLevelErrorBody]`
- **Error**: `SetV2LoggingLevelErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2LoggingLevelRequest` | `amazon_iot_device_management/models/v2_logging_level_request.py` |
| `V2LoggingLevelRequestDict` | `amazon_iot_device_management/models/v2_logging_level_request.py` |
| `SetV2LoggingLevelErrorBody` | `amazon_iot_device_management/errors/set_v2_logging_level_error.py` |

