<!-- Generated file — do not edit; regenerated with the SDK. -->

# MetricValues — operations

Accessor: `client.metric_values` · Source: `amazon_iot_device_management/apis/metric_values.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.metric_values.list_metric_values

- **Route**: `GET /metric-values#thingName&metricName&startTime&endTime`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_metric_values(thing_name: str, metric_name: str, start_time: RFC3339DateTime, end_time: RFC3339DateTime, *, dimension_name: str | None = None, dimension_value_operator: DimensionValueOperatorOrStr | None = None, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`, `metric_name`, `start_time`, `end_time`
- **Params**: `thing_name` — query `thingName` · `metric_name` — query `metricName` · `start_time` — query `startTime` · `end_time` — query `endTime` · `dimension_name` — query `dimensionName` · `dimension_value_operator` — query `dimensionValueOperator` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListMetricValuesResponse`
- **Returns (raw)**: `ApiResult[ListMetricValuesResponse, ListMetricValuesErrorBody]`
- **Error**: `ListMetricValuesErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DimensionValueOperatorOrStr` | `amazon_iot_device_management/models/enums/dimension_value_operator.py` |
| `ListMetricValuesResponse` | `amazon_iot_device_management/models/list_metric_values_response.py` |
| `ListMetricValuesErrorBody` | `amazon_iot_device_management/errors/list_metric_values_error.py` |

