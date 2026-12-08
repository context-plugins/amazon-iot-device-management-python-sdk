<!-- Generated file — do not edit; regenerated with the SDK. -->

# Indices — operations

Accessor: `client.indices` · Source: `amazon_iot_device_management/apis/indices.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.indices.describe_index

- **Route**: `GET /indices/{indexName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_index(index_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `index_name`
- **Params**: `index_name` — path `indexName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeIndexResponse`
- **Returns (raw)**: `ApiResult[DescribeIndexResponse, DescribeIndexErrorBody]`
- **Error**: `DescribeIndexErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeIndexResponse` | `amazon_iot_device_management/models/describe_index_response.py` |
| `DescribeIndexErrorBody` | `amazon_iot_device_management/errors/describe_index_error.py` |

### client.indices.get_buckets_aggregation

- **Route**: `POST /indices/buckets`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def get_buckets_aggregation(body: IndicesBucketsRequest | IndicesBucketsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `GetBucketsAggregationResponse`
- **Returns (raw)**: `ApiResult[GetBucketsAggregationResponse, GetBucketsAggregationErrorBody]`
- **Error**: `GetBucketsAggregationErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486, 487, 488] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IndicesBucketsRequest` | `amazon_iot_device_management/models/indices_buckets_request.py` |
| `IndicesBucketsRequestDict` | `amazon_iot_device_management/models/indices_buckets_request.py` |
| `GetBucketsAggregationResponse` | `amazon_iot_device_management/models/get_buckets_aggregation_response.py` |
| `GetBucketsAggregationErrorBody` | `amazon_iot_device_management/errors/get_buckets_aggregation_error.py` |

### client.indices.get_cardinality

- **Route**: `POST /indices/cardinality`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def get_cardinality(body: IndicesCardinalityRequest | IndicesCardinalityRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `GetCardinalityResponse`
- **Returns (raw)**: `ApiResult[GetCardinalityResponse, GetCardinalityErrorBody]`
- **Error**: `GetCardinalityErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486, 487, 488] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IndicesCardinalityRequest` | `amazon_iot_device_management/models/indices_cardinality_request.py` |
| `IndicesCardinalityRequestDict` | `amazon_iot_device_management/models/indices_cardinality_request.py` |
| `GetCardinalityResponse` | `amazon_iot_device_management/models/get_cardinality_response.py` |
| `GetCardinalityErrorBody` | `amazon_iot_device_management/errors/get_cardinality_error.py` |

### client.indices.get_percentiles

- **Route**: `POST /indices/percentiles`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def get_percentiles(body: IndicesPercentilesRequest | IndicesPercentilesRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `GetPercentilesResponse`
- **Returns (raw)**: `ApiResult[GetPercentilesResponse, GetPercentilesErrorBody]`
- **Error**: `GetPercentilesErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486, 487, 488] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IndicesPercentilesRequest` | `amazon_iot_device_management/models/indices_percentiles_request.py` |
| `IndicesPercentilesRequestDict` | `amazon_iot_device_management/models/indices_percentiles_request.py` |
| `GetPercentilesResponse` | `amazon_iot_device_management/models/get_percentiles_response.py` |
| `GetPercentilesErrorBody` | `amazon_iot_device_management/errors/get_percentiles_error.py` |

### client.indices.get_statistics

- **Route**: `POST /indices/statistics`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def get_statistics(body: IndicesStatisticsRequest | IndicesStatisticsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `GetStatisticsResponse`
- **Returns (raw)**: `ApiResult[GetStatisticsResponse, GetStatisticsErrorBody]`
- **Error**: `GetStatisticsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486, 487, 488] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IndicesStatisticsRequest` | `amazon_iot_device_management/models/indices_statistics_request.py` |
| `IndicesStatisticsRequestDict` | `amazon_iot_device_management/models/indices_statistics_request.py` |
| `GetStatisticsResponse` | `amazon_iot_device_management/models/get_statistics_response.py` |
| `GetStatisticsErrorBody` | `amazon_iot_device_management/errors/get_statistics_error.py` |

### client.indices.list_indices

- **Route**: `GET /indices`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_indices(*, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListIndicesResponse`
- **Returns (raw)**: `ApiResult[ListIndicesResponse, ListIndicesErrorBody]`
- **Error**: `ListIndicesErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListIndicesResponse` | `amazon_iot_device_management/models/list_indices_response.py` |
| `ListIndicesErrorBody` | `amazon_iot_device_management/errors/list_indices_error.py` |

### client.indices.search_index

- **Route**: `POST /indices/search`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def search_index(body: IndicesSearchRequest | IndicesSearchRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `SearchIndexResponse`
- **Returns (raw)**: `ApiResult[SearchIndexResponse, SearchIndexErrorBody]`
- **Error**: `SearchIndexErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486, 487] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IndicesSearchRequest` | `amazon_iot_device_management/models/indices_search_request.py` |
| `IndicesSearchRequestDict` | `amazon_iot_device_management/models/indices_search_request.py` |
| `SearchIndexResponse` | `amazon_iot_device_management/models/search_index_response.py` |
| `SearchIndexErrorBody` | `amazon_iot_device_management/errors/search_index_error.py` |

