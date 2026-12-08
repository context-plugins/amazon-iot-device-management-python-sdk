<!-- Generated file — do not edit; regenerated with the SDK. -->

# Destinations — operations

Accessor: `client.destinations` · Source: `amazon_iot_device_management/apis/destinations.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.destinations.create_topic_rule_destination

- **Route**: `POST /destinations`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_topic_rule_destination(body: DestinationsRequest | DestinationsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreateTopicRuleDestinationResponse`
- **Returns (raw)**: `ApiResult[CreateTopicRuleDestinationResponse, CreateTopicRuleDestinationErrorBody]`
- **Error**: `CreateTopicRuleDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DestinationsRequest` | `amazon_iot_device_management/models/destinations_request.py` |
| `DestinationsRequestDict` | `amazon_iot_device_management/models/destinations_request.py` |
| `CreateTopicRuleDestinationResponse` | `amazon_iot_device_management/models/create_topic_rule_destination_response.py` |
| `CreateTopicRuleDestinationErrorBody` | `amazon_iot_device_management/errors/create_topic_rule_destination_error.py` |

### client.destinations.delete_topic_rule_destination

- **Route**: `DELETE /destinations/{arn}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_topic_rule_destination(arn: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — path · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteTopicRuleDestinationErrorBody]`
- **Error**: `DeleteTopicRuleDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteTopicRuleDestinationErrorBody` | `amazon_iot_device_management/errors/delete_topic_rule_destination_error.py` |

### client.destinations.get_topic_rule_destination

- **Route**: `GET /destinations/{arn}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def get_topic_rule_destination(arn: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — path · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `GetTopicRuleDestinationResponse`
- **Returns (raw)**: `ApiResult[GetTopicRuleDestinationResponse, GetTopicRuleDestinationErrorBody]`
- **Error**: `GetTopicRuleDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetTopicRuleDestinationResponse` | `amazon_iot_device_management/models/get_topic_rule_destination_response.py` |
| `GetTopicRuleDestinationErrorBody` | `amazon_iot_device_management/errors/get_topic_rule_destination_error.py` |

### client.destinations.list_topic_rule_destinations

- **Route**: `GET /destinations`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_topic_rule_destinations(*, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListTopicRuleDestinationsResponse`
- **Returns (raw)**: `ApiResult[ListTopicRuleDestinationsResponse, ListTopicRuleDestinationsErrorBody]`
- **Error**: `ListTopicRuleDestinationsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTopicRuleDestinationsResponse` | `amazon_iot_device_management/models/list_topic_rule_destinations_response.py` |
| `ListTopicRuleDestinationsErrorBody` | `amazon_iot_device_management/errors/list_topic_rule_destinations_error.py` |

### client.destinations.update_topic_rule_destination

- **Route**: `PATCH /destinations`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_topic_rule_destination(body: DestinationsRequestUpdateTopicRuleDestination | DestinationsRequestUpdateTopicRuleDestinationDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateTopicRuleDestinationErrorBody]`
- **Error**: `UpdateTopicRuleDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DestinationsRequestUpdateTopicRuleDestination` | `amazon_iot_device_management/models/destinations_request_update_topic_rule_destination.py` |
| `DestinationsRequestUpdateTopicRuleDestinationDict` | `amazon_iot_device_management/models/destinations_request_update_topic_rule_destination.py` |
| `UpdateTopicRuleDestinationErrorBody` | `amazon_iot_device_management/errors/update_topic_rule_destination_error.py` |

