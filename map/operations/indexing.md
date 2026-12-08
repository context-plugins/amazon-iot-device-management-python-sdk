<!-- Generated file — do not edit; regenerated with the SDK. -->

# Indexing — operations

Accessor: `client.indexing` · Source: `amazon_iot_device_management/apis/indexing.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.indexing.get_indexing_configuration

- **Route**: `GET /indexing/config`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def get_indexing_configuration(*, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `GetIndexingConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetIndexingConfigurationResponse, GetIndexingConfigurationErrorBody]`
- **Error**: `GetIndexingConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetIndexingConfigurationResponse` | `amazon_iot_device_management/models/get_indexing_configuration_response.py` |
| `GetIndexingConfigurationErrorBody` | `amazon_iot_device_management/errors/get_indexing_configuration_error.py` |

### client.indexing.update_indexing_configuration

- **Route**: `POST /indexing/config`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_indexing_configuration(body: IndexingConfigRequest | IndexingConfigRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateIndexingConfigurationErrorBody]`
- **Error**: `UpdateIndexingConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IndexingConfigRequest` | `amazon_iot_device_management/models/indexing_config_request.py` |
| `IndexingConfigRequestDict` | `amazon_iot_device_management/models/indexing_config_request.py` |
| `UpdateIndexingConfigurationErrorBody` | `amazon_iot_device_management/errors/update_indexing_configuration_error.py` |

