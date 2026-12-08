<!-- Generated file — do not edit; regenerated with the SDK. -->

# EventConfigurationsApi — operations

Accessor: `client.event_configurations_api` · Source: `amazon_iot_device_management/apis/event_configurations_api.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.event_configurations_api.describe_event_configurations

- **Route**: `GET /event-configurations`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_event_configurations(*, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeEventConfigurationsResponse`
- **Returns (raw)**: `ApiResult[DescribeEventConfigurationsResponse, DescribeEventConfigurationsErrorBody]`
- **Error**: `DescribeEventConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeEventConfigurationsResponse` | `amazon_iot_device_management/models/describe_event_configurations_response.py` |
| `DescribeEventConfigurationsErrorBody` | `amazon_iot_device_management/errors/describe_event_configurations_error.py` |

### client.event_configurations_api.update_event_configurations

- **Route**: `PATCH /event-configurations`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_event_configurations(body: EventConfigurationsRequest | EventConfigurationsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateEventConfigurationsErrorBody]`
- **Error**: `UpdateEventConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EventConfigurationsRequest` | `amazon_iot_device_management/models/event_configurations_request.py` |
| `EventConfigurationsRequestDict` | `amazon_iot_device_management/models/event_configurations_request.py` |
| `UpdateEventConfigurationsErrorBody` | `amazon_iot_device_management/errors/update_event_configurations_error.py` |

