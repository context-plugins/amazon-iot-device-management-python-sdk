<!-- Generated file — do not edit; regenerated with the SDK. -->

# Principals — operations

Accessor: `client.principals` · Source: `amazon_iot_device_management/apis/principals.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.principals.list_principal_things

- **Route**: `GET /principals/things#x-amzn-principal`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_principal_things(x_amzn_principal: str, *, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amzn_principal`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `x_amzn_principal` — header `x-amzn-principal` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListPrincipalThingsResponse`
- **Returns (raw)**: `ApiResult[ListPrincipalThingsResponse, ListPrincipalThingsErrorBody]`
- **Error**: `ListPrincipalThingsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPrincipalThingsResponse` | `amazon_iot_device_management/models/list_principal_things_response.py` |
| `ListPrincipalThingsErrorBody` | `amazon_iot_device_management/errors/list_principal_things_error.py` |

