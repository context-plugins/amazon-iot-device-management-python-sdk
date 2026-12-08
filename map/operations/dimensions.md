<!-- Generated file — do not edit; regenerated with the SDK. -->

# Dimensions — operations

Accessor: `client.dimensions` · Source: `amazon_iot_device_management/apis/dimensions.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.dimensions.create_dimension

- **Route**: `POST /dimensions/{name}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_dimension(name: str, body: DimensionsRequest | DimensionsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`, `body`
- **Params**: `name` — path · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreateDimensionResponse`
- **Returns (raw)**: `ApiResult[CreateDimensionResponse, CreateDimensionErrorBody]`
- **Error**: `CreateDimensionErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DimensionsRequest` | `amazon_iot_device_management/models/dimensions_request.py` |
| `DimensionsRequestDict` | `amazon_iot_device_management/models/dimensions_request.py` |
| `CreateDimensionResponse` | `amazon_iot_device_management/models/create_dimension_response.py` |
| `CreateDimensionErrorBody` | `amazon_iot_device_management/errors/create_dimension_error.py` |

### client.dimensions.delete_dimension

- **Route**: `DELETE /dimensions/{name}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_dimension(name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteDimensionErrorBody]`
- **Error**: `DeleteDimensionErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDimensionErrorBody` | `amazon_iot_device_management/errors/delete_dimension_error.py` |

### client.dimensions.describe_dimension

- **Route**: `GET /dimensions/{name}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_dimension(name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeDimensionResponse`
- **Returns (raw)**: `ApiResult[DescribeDimensionResponse, DescribeDimensionErrorBody]`
- **Error**: `DescribeDimensionErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDimensionResponse` | `amazon_iot_device_management/models/describe_dimension_response.py` |
| `DescribeDimensionErrorBody` | `amazon_iot_device_management/errors/describe_dimension_error.py` |

### client.dimensions.list_dimensions

- **Route**: `GET /dimensions`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_dimensions(*, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListDimensionsResponse`
- **Returns (raw)**: `ApiResult[ListDimensionsResponse, ListDimensionsErrorBody]`
- **Error**: `ListDimensionsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDimensionsResponse` | `amazon_iot_device_management/models/list_dimensions_response.py` |
| `ListDimensionsErrorBody` | `amazon_iot_device_management/errors/list_dimensions_error.py` |

### client.dimensions.update_dimension

- **Route**: `PATCH /dimensions/{name}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_dimension(name: str, body: DimensionsRequestUpdateDimension | DimensionsRequestUpdateDimensionDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`, `body`
- **Params**: `name` — path · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `UpdateDimensionResponse`
- **Returns (raw)**: `ApiResult[UpdateDimensionResponse, UpdateDimensionErrorBody]`
- **Error**: `UpdateDimensionErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DimensionsRequestUpdateDimension` | `amazon_iot_device_management/models/dimensions_request_update_dimension.py` |
| `DimensionsRequestUpdateDimensionDict` | `amazon_iot_device_management/models/dimensions_request_update_dimension.py` |
| `UpdateDimensionResponse` | `amazon_iot_device_management/models/update_dimension_response.py` |
| `UpdateDimensionErrorBody` | `amazon_iot_device_management/errors/update_dimension_error.py` |

