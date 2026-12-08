<!-- Generated file — do not edit; regenerated with the SDK. -->

# Endpoint — operations

Accessor: `client.endpoint` · Source: `amazon_iot_device_management/apis/endpoint.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.endpoint.describe_endpoint

- **Route**: `GET /endpoint`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_endpoint(*, endpoint_type: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `endpoint_type` — query `endpointType` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeEndpointResponse`
- **Returns (raw)**: `ApiResult[DescribeEndpointResponse, DescribeEndpointErrorBody]`
- **Error**: `DescribeEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeEndpointResponse` | `amazon_iot_device_management/models/describe_endpoint_response.py` |
| `DescribeEndpointErrorBody` | `amazon_iot_device_management/errors/describe_endpoint_error.py` |

