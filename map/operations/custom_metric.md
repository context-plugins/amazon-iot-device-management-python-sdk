<!-- Generated file — do not edit; regenerated with the SDK. -->

# CustomMetric — operations

Accessor: `client.custom_metric` · Source: `amazon_iot_device_management/apis/custom_metric.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.custom_metric.create_custom_metric

- **Route**: `POST /custom-metric/{metricName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_custom_metric(metric_name: str, body: CustomMetricRequest | CustomMetricRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `metric_name`, `body`
- **Params**: `metric_name` — path `metricName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreateCustomMetricResponse`
- **Returns (raw)**: `ApiResult[CreateCustomMetricResponse, CreateCustomMetricErrorBody]`
- **Error**: `CreateCustomMetricErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomMetricRequest` | `amazon_iot_device_management/models/custom_metric_request.py` |
| `CustomMetricRequestDict` | `amazon_iot_device_management/models/custom_metric_request.py` |
| `CreateCustomMetricResponse` | `amazon_iot_device_management/models/create_custom_metric_response.py` |
| `CreateCustomMetricErrorBody` | `amazon_iot_device_management/errors/create_custom_metric_error.py` |

### client.custom_metric.delete_custom_metric

- **Route**: `DELETE /custom-metric/{metricName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_custom_metric(metric_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `metric_name`
- **Params**: `metric_name` — path `metricName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteCustomMetricErrorBody]`
- **Error**: `DeleteCustomMetricErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCustomMetricErrorBody` | `amazon_iot_device_management/errors/delete_custom_metric_error.py` |

### client.custom_metric.describe_custom_metric

- **Route**: `GET /custom-metric/{metricName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_custom_metric(metric_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `metric_name`
- **Params**: `metric_name` — path `metricName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeCustomMetricResponse`
- **Returns (raw)**: `ApiResult[DescribeCustomMetricResponse, DescribeCustomMetricErrorBody]`
- **Error**: `DescribeCustomMetricErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeCustomMetricResponse` | `amazon_iot_device_management/models/describe_custom_metric_response.py` |
| `DescribeCustomMetricErrorBody` | `amazon_iot_device_management/errors/describe_custom_metric_error.py` |

### client.custom_metric.update_custom_metric

- **Route**: `PATCH /custom-metric/{metricName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_custom_metric(metric_name: str, body: CustomMetricRequestUpdateCustomMetric | CustomMetricRequestUpdateCustomMetricDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `metric_name`, `body`
- **Params**: `metric_name` — path `metricName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `UpdateCustomMetricResponse`
- **Returns (raw)**: `ApiResult[UpdateCustomMetricResponse, UpdateCustomMetricErrorBody]`
- **Error**: `UpdateCustomMetricErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomMetricRequestUpdateCustomMetric` | `amazon_iot_device_management/models/custom_metric_request_update_custom_metric.py` |
| `CustomMetricRequestUpdateCustomMetricDict` | `amazon_iot_device_management/models/custom_metric_request_update_custom_metric.py` |
| `UpdateCustomMetricResponse` | `amazon_iot_device_management/models/update_custom_metric_response.py` |
| `UpdateCustomMetricErrorBody` | `amazon_iot_device_management/errors/update_custom_metric_error.py` |

