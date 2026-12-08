<!-- Generated file — do not edit; regenerated with the SDK. -->

# FleetMetric — operations

Accessor: `client.fleet_metric` · Source: `amazon_iot_device_management/apis/fleet_metric.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.fleet_metric.create_fleet_metric

- **Route**: `PUT /fleet-metric/{metricName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_fleet_metric(metric_name: str, body: FleetMetricRequest | FleetMetricRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `metric_name`, `body`
- **Params**: `metric_name` — path `metricName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreateFleetMetricResponse`
- **Returns (raw)**: `ApiResult[CreateFleetMetricResponse, CreateFleetMetricErrorBody]`
- **Error**: `CreateFleetMetricErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486, 487, 488, 489, 490] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FleetMetricRequest` | `amazon_iot_device_management/models/fleet_metric_request.py` |
| `FleetMetricRequestDict` | `amazon_iot_device_management/models/fleet_metric_request.py` |
| `CreateFleetMetricResponse` | `amazon_iot_device_management/models/create_fleet_metric_response.py` |
| `CreateFleetMetricErrorBody` | `amazon_iot_device_management/errors/create_fleet_metric_error.py` |

### client.fleet_metric.delete_fleet_metric

- **Route**: `DELETE /fleet-metric/{metricName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_fleet_metric(metric_name: str, *, expected_version: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `metric_name`
- **Params**: `metric_name` — path `metricName` · `expected_version` — query `expectedVersion` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteFleetMetricErrorBody]`
- **Error**: `DeleteFleetMetricErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteFleetMetricErrorBody` | `amazon_iot_device_management/errors/delete_fleet_metric_error.py` |

### client.fleet_metric.describe_fleet_metric

- **Route**: `GET /fleet-metric/{metricName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_fleet_metric(metric_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `metric_name`
- **Params**: `metric_name` — path `metricName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeFleetMetricResponse`
- **Returns (raw)**: `ApiResult[DescribeFleetMetricResponse, DescribeFleetMetricErrorBody]`
- **Error**: `DescribeFleetMetricErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeFleetMetricResponse` | `amazon_iot_device_management/models/describe_fleet_metric_response.py` |
| `DescribeFleetMetricErrorBody` | `amazon_iot_device_management/errors/describe_fleet_metric_error.py` |

### client.fleet_metric.update_fleet_metric

- **Route**: `PATCH /fleet-metric/{metricName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_fleet_metric(metric_name: str, body: FleetMetricRequestUpdateFleetMetric | FleetMetricRequestUpdateFleetMetricDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `metric_name`, `body`
- **Params**: `metric_name` — path `metricName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateFleetMetricErrorBody]`
- **Error**: `UpdateFleetMetricErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486, 487, 488, 489] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FleetMetricRequestUpdateFleetMetric` | `amazon_iot_device_management/models/fleet_metric_request_update_fleet_metric.py` |
| `FleetMetricRequestUpdateFleetMetricDict` | `amazon_iot_device_management/models/fleet_metric_request_update_fleet_metric.py` |
| `UpdateFleetMetricErrorBody` | `amazon_iot_device_management/errors/update_fleet_metric_error.py` |

