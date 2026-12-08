<!-- Generated file — do not edit; regenerated with the SDK. -->

# Authorizer — operations

Accessor: `client.authorizer` · Source: `amazon_iot_device_management/apis/authorizer.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.authorizer.create_authorizer

- **Route**: `POST /authorizer/{authorizerName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_authorizer(authorizer_name: str, body: AuthorizerRequest | AuthorizerRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `authorizer_name`, `body`
- **Params**: `authorizer_name` — path `authorizerName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreateAuthorizerResponse`
- **Returns (raw)**: `ApiResult[CreateAuthorizerResponse, CreateAuthorizerErrorBody]`
- **Error**: `CreateAuthorizerErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuthorizerRequest` | `amazon_iot_device_management/models/authorizer_request.py` |
| `AuthorizerRequestDict` | `amazon_iot_device_management/models/authorizer_request.py` |
| `CreateAuthorizerResponse` | `amazon_iot_device_management/models/create_authorizer_response.py` |
| `CreateAuthorizerErrorBody` | `amazon_iot_device_management/errors/create_authorizer_error.py` |

### client.authorizer.delete_authorizer

- **Route**: `DELETE /authorizer/{authorizerName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_authorizer(authorizer_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `authorizer_name`
- **Params**: `authorizer_name` — path `authorizerName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAuthorizerErrorBody]`
- **Error**: `DeleteAuthorizerErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAuthorizerErrorBody` | `amazon_iot_device_management/errors/delete_authorizer_error.py` |

### client.authorizer.describe_authorizer

- **Route**: `GET /authorizer/{authorizerName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_authorizer(authorizer_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `authorizer_name`
- **Params**: `authorizer_name` — path `authorizerName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeAuthorizerResponse`
- **Returns (raw)**: `ApiResult[DescribeAuthorizerResponse, DescribeAuthorizerErrorBody]`
- **Error**: `DescribeAuthorizerErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeAuthorizerResponse` | `amazon_iot_device_management/models/describe_authorizer_response.py` |
| `DescribeAuthorizerErrorBody` | `amazon_iot_device_management/errors/describe_authorizer_error.py` |

### client.authorizer.test_invoke_authorizer

- **Route**: `POST /authorizer/{authorizerName}/test`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def test_invoke_authorizer(authorizer_name: str, body: AuthorizerTestRequest | AuthorizerTestRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `authorizer_name`, `body`
- **Params**: `authorizer_name` — path `authorizerName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `TestInvokeAuthorizerResponse`
- **Returns (raw)**: `ApiResult[TestInvokeAuthorizerResponse, TestInvokeAuthorizerErrorBody]`
- **Error**: `TestInvokeAuthorizerErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuthorizerTestRequest` | `amazon_iot_device_management/models/authorizer_test_request.py` |
| `AuthorizerTestRequestDict` | `amazon_iot_device_management/models/authorizer_test_request.py` |
| `TestInvokeAuthorizerResponse` | `amazon_iot_device_management/models/test_invoke_authorizer_response.py` |
| `TestInvokeAuthorizerErrorBody` | `amazon_iot_device_management/errors/test_invoke_authorizer_error.py` |

### client.authorizer.update_authorizer

- **Route**: `PUT /authorizer/{authorizerName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_authorizer(authorizer_name: str, body: AuthorizerRequestUpdateAuthorizer | AuthorizerRequestUpdateAuthorizerDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `authorizer_name`, `body`
- **Params**: `authorizer_name` — path `authorizerName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `UpdateAuthorizerResponse`
- **Returns (raw)**: `ApiResult[UpdateAuthorizerResponse, UpdateAuthorizerErrorBody]`
- **Error**: `UpdateAuthorizerErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuthorizerRequestUpdateAuthorizer` | `amazon_iot_device_management/models/authorizer_request_update_authorizer.py` |
| `AuthorizerRequestUpdateAuthorizerDict` | `amazon_iot_device_management/models/authorizer_request_update_authorizer.py` |
| `UpdateAuthorizerResponse` | `amazon_iot_device_management/models/update_authorizer_response.py` |
| `UpdateAuthorizerErrorBody` | `amazon_iot_device_management/errors/update_authorizer_error.py` |

