<!-- Generated file — do not edit; regenerated with the SDK. -->

# LoggingOptionsApi — operations

Accessor: `client.logging_options_api` · Source: `amazon_iot_device_management/apis/logging_options_api.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.logging_options_api.get_logging_options

- **Route**: `GET /loggingOptions`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def get_logging_options(*, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `GetLoggingOptionsResponse`
- **Returns (raw)**: `ApiResult[GetLoggingOptionsResponse, GetLoggingOptionsErrorBody]`
- **Error**: `GetLoggingOptionsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetLoggingOptionsResponse` | `amazon_iot_device_management/models/get_logging_options_response.py` |
| `GetLoggingOptionsErrorBody` | `amazon_iot_device_management/errors/get_logging_options_error.py` |

### client.logging_options_api.set_logging_options

- **Route**: `POST /loggingOptions`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def set_logging_options(body: LoggingOptionsRequest | LoggingOptionsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetLoggingOptionsErrorBody]`
- **Error**: `SetLoggingOptionsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LoggingOptionsRequest` | `amazon_iot_device_management/models/logging_options_request.py` |
| `LoggingOptionsRequestDict` | `amazon_iot_device_management/models/logging_options_request.py` |
| `SetLoggingOptionsErrorBody` | `amazon_iot_device_management/errors/set_logging_options_error.py` |

