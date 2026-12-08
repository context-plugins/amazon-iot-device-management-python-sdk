<!-- Generated file — do not edit; regenerated with the SDK. -->

# OtaUpdates — operations

Accessor: `client.ota_updates` · Source: `amazon_iot_device_management/apis/ota_updates.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ota_updates.create_ota_update

- **Route**: `POST /otaUpdates/{otaUpdateId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_ota_update(ota_update_id: str, body: OtaUpdatesRequest | OtaUpdatesRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ota_update_id`, `body`
- **Params**: `ota_update_id` — path `otaUpdateId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreateOtaUpdateResponse`
- **Returns (raw)**: `ApiResult[CreateOtaUpdateResponse, CreateOtaUpdateErrorBody]`
- **Error**: `CreateOtaUpdateErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486, 487] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OtaUpdatesRequest` | `amazon_iot_device_management/models/ota_updates_request.py` |
| `OtaUpdatesRequestDict` | `amazon_iot_device_management/models/ota_updates_request.py` |
| `CreateOtaUpdateResponse` | `amazon_iot_device_management/models/create_ota_update_response.py` |
| `CreateOtaUpdateErrorBody` | `amazon_iot_device_management/errors/create_ota_update_error.py` |

### client.ota_updates.delete_ota_update

- **Route**: `DELETE /otaUpdates/{otaUpdateId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_ota_update(ota_update_id: str, *, delete_stream: bool | None = None, force_delete_aws_job: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ota_update_id`
- **Params**: `ota_update_id` — path `otaUpdateId` · `delete_stream` — query `deleteStream` · `force_delete_aws_job` — query `forceDeleteAWSJob` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteOtaUpdateErrorBody]`
- **Error**: `DeleteOtaUpdateErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteOtaUpdateErrorBody` | `amazon_iot_device_management/errors/delete_ota_update_error.py` |

### client.ota_updates.get_ota_update

- **Route**: `GET /otaUpdates/{otaUpdateId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def get_ota_update(ota_update_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ota_update_id`
- **Params**: `ota_update_id` — path `otaUpdateId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `GetOtaUpdateResponse`
- **Returns (raw)**: `ApiResult[GetOtaUpdateResponse, GetOtaUpdateErrorBody]`
- **Error**: `GetOtaUpdateErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetOtaUpdateResponse` | `amazon_iot_device_management/models/get_ota_update_response.py` |
| `GetOtaUpdateErrorBody` | `amazon_iot_device_management/errors/get_ota_update_error.py` |

### client.ota_updates.list_ota_updates

- **Route**: `GET /otaUpdates`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_ota_updates(*, max_results: int | None = None, next_token: str | None = None, ota_update_status: OtaUpdateStatusOrStr | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `ota_update_status` — query `otaUpdateStatus` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListOtaUpdatesResponse`
- **Returns (raw)**: `ApiResult[ListOtaUpdatesResponse, ListOtaUpdatesErrorBody]`
- **Error**: `ListOtaUpdatesErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OtaUpdateStatusOrStr` | `amazon_iot_device_management/models/enums/ota_update_status.py` |
| `ListOtaUpdatesResponse` | `amazon_iot_device_management/models/list_ota_updates_response.py` |
| `ListOtaUpdatesErrorBody` | `amazon_iot_device_management/errors/list_ota_updates_error.py` |

