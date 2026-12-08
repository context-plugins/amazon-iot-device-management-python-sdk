<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tags — operations

Accessor: `client.tags` · Source: `amazon_iot_device_management/apis/tags.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tags.list_tags_for_resource

- **Route**: `GET /tags#resourceArn`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_tags_for_resource(resource_arn: str, *, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — query `resourceArn` · `next_token` — query `nextToken` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTagsForResourceResponse` | `amazon_iot_device_management/models/list_tags_for_resource_response.py` |
| `ListTagsForResourceErrorBody` | `amazon_iot_device_management/errors/list_tags_for_resource_error.py` |

### client.tags.tag_resource

- **Route**: `POST /tags`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def tag_resource(body: TagsRequest | TagsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsRequest` | `amazon_iot_device_management/models/tags_request.py` |
| `TagsRequestDict` | `amazon_iot_device_management/models/tags_request.py` |
| `TagResourceErrorBody` | `amazon_iot_device_management/errors/tag_resource_error.py` |

