<!-- Generated file — do not edit; regenerated with the SDK. -->

# Streams — operations

Accessor: `client.streams` · Source: `amazon_iot_device_management/apis/streams.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.streams.create_stream

- **Route**: `POST /streams/{streamId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_stream(stream_id: str, body: StreamsRequest | StreamsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `stream_id`, `body`
- **Params**: `stream_id` — path `streamId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreateStreamResponse`
- **Returns (raw)**: `ApiResult[CreateStreamResponse, CreateStreamErrorBody]`
- **Error**: `CreateStreamErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486, 487] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StreamsRequest` | `amazon_iot_device_management/models/streams_request.py` |
| `StreamsRequestDict` | `amazon_iot_device_management/models/streams_request.py` |
| `CreateStreamResponse` | `amazon_iot_device_management/models/create_stream_response.py` |
| `CreateStreamErrorBody` | `amazon_iot_device_management/errors/create_stream_error.py` |

### client.streams.delete_stream

- **Route**: `DELETE /streams/{streamId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_stream(stream_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `stream_id`
- **Params**: `stream_id` — path `streamId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteStreamErrorBody]`
- **Error**: `DeleteStreamErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteStreamErrorBody` | `amazon_iot_device_management/errors/delete_stream_error.py` |

### client.streams.describe_stream

- **Route**: `GET /streams/{streamId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_stream(stream_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `stream_id`
- **Params**: `stream_id` — path `streamId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeStreamResponse`
- **Returns (raw)**: `ApiResult[DescribeStreamResponse, DescribeStreamErrorBody]`
- **Error**: `DescribeStreamErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeStreamResponse` | `amazon_iot_device_management/models/describe_stream_response.py` |
| `DescribeStreamErrorBody` | `amazon_iot_device_management/errors/describe_stream_error.py` |

### client.streams.list_streams

- **Route**: `GET /streams`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_streams(*, max_results: int | None = None, next_token: str | None = None, is_ascending_order: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `is_ascending_order` — query `isAscendingOrder` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListStreamsResponse`
- **Returns (raw)**: `ApiResult[ListStreamsResponse, ListStreamsErrorBody]`
- **Error**: `ListStreamsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListStreamsResponse` | `amazon_iot_device_management/models/list_streams_response.py` |
| `ListStreamsErrorBody` | `amazon_iot_device_management/errors/list_streams_error.py` |

### client.streams.update_stream

- **Route**: `PUT /streams/{streamId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_stream(stream_id: str, body: StreamsRequestUpdateStream | StreamsRequestUpdateStreamDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `stream_id`, `body`
- **Params**: `stream_id` — path `streamId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `UpdateStreamResponse`
- **Returns (raw)**: `ApiResult[UpdateStreamResponse, UpdateStreamErrorBody]`
- **Error**: `UpdateStreamErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StreamsRequestUpdateStream` | `amazon_iot_device_management/models/streams_request_update_stream.py` |
| `StreamsRequestUpdateStreamDict` | `amazon_iot_device_management/models/streams_request_update_stream.py` |
| `UpdateStreamResponse` | `amazon_iot_device_management/models/update_stream_response.py` |
| `UpdateStreamErrorBody` | `amazon_iot_device_management/errors/update_stream_error.py` |

