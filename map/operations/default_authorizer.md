<!-- Generated file — do not edit; regenerated with the SDK. -->

# DefaultAuthorizer — operations

Accessor: `client.default_authorizer` · Source: `amazon_iot_device_management/apis/default_authorizer.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.default_authorizer.clear_default_authorizer

- **Route**: `DELETE /default-authorizer`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def clear_default_authorizer(*, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ClearDefaultAuthorizerErrorBody]`
- **Error**: `ClearDefaultAuthorizerErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ClearDefaultAuthorizerErrorBody` | `amazon_iot_device_management/errors/clear_default_authorizer_error.py` |

### client.default_authorizer.describe_default_authorizer

- **Route**: `GET /default-authorizer`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_default_authorizer(*, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeDefaultAuthorizerResponse`
- **Returns (raw)**: `ApiResult[DescribeDefaultAuthorizerResponse, DescribeDefaultAuthorizerErrorBody]`
- **Error**: `DescribeDefaultAuthorizerErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDefaultAuthorizerResponse` | `amazon_iot_device_management/models/describe_default_authorizer_response.py` |
| `DescribeDefaultAuthorizerErrorBody` | `amazon_iot_device_management/errors/describe_default_authorizer_error.py` |

### client.default_authorizer.set_default_authorizer

- **Route**: `POST /default-authorizer`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def set_default_authorizer(body: DefaultAuthorizerRequest | DefaultAuthorizerRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `SetDefaultAuthorizerResponse`
- **Returns (raw)**: `ApiResult[SetDefaultAuthorizerResponse, SetDefaultAuthorizerErrorBody]`
- **Error**: `SetDefaultAuthorizerErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DefaultAuthorizerRequest` | `amazon_iot_device_management/models/default_authorizer_request.py` |
| `DefaultAuthorizerRequestDict` | `amazon_iot_device_management/models/default_authorizer_request.py` |
| `SetDefaultAuthorizerResponse` | `amazon_iot_device_management/models/set_default_authorizer_response.py` |
| `SetDefaultAuthorizerErrorBody` | `amazon_iot_device_management/errors/set_default_authorizer_error.py` |

