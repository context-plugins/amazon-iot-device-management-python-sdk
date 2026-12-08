<!-- Generated file — do not edit; regenerated with the SDK. -->

# CacertificateApi — operations

Accessor: `client.cacertificate_api` · Source: `amazon_iot_device_management/apis/cacertificate_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.cacertificate_api.delete_ca_certificate

- **Route**: `DELETE /cacertificate/{caCertificateId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_ca_certificate(ca_certificate_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ca_certificate_id`
- **Params**: `ca_certificate_id` — path `caCertificateId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteCaCertificateErrorBody]`
- **Error**: `DeleteCaCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCaCertificateErrorBody` | `amazon_iot_device_management/errors/delete_ca_certificate_error.py` |

### client.cacertificate_api.describe_ca_certificate

- **Route**: `GET /cacertificate/{caCertificateId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_ca_certificate(ca_certificate_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ca_certificate_id`
- **Params**: `ca_certificate_id` — path `caCertificateId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeCaCertificateResponse`
- **Returns (raw)**: `ApiResult[DescribeCaCertificateResponse, DescribeCaCertificateErrorBody]`
- **Error**: `DescribeCaCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeCaCertificateResponse` | `amazon_iot_device_management/models/describe_ca_certificate_response.py` |
| `DescribeCaCertificateErrorBody` | `amazon_iot_device_management/errors/describe_ca_certificate_error.py` |

### client.cacertificate_api.register_ca_certificate

- **Route**: `POST /cacertificate`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def register_ca_certificate(body: CacertificateRequestRegisterCaCertificate | CacertificateRequestRegisterCaCertificateDict, *, set_as_active: bool | None = None, allow_auto_registration: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `set_as_active` — query `setAsActive` · `allow_auto_registration` — query `allowAutoRegistration` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `RegisterCaCertificateResponse`
- **Returns (raw)**: `ApiResult[RegisterCaCertificateResponse, RegisterCaCertificateErrorBody]`
- **Error**: `RegisterCaCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486, 487, 488, 489] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CacertificateRequestRegisterCaCertificate` | `amazon_iot_device_management/models/cacertificate_request_register_ca_certificate.py` |
| `CacertificateRequestRegisterCaCertificateDict` | `amazon_iot_device_management/models/cacertificate_request_register_ca_certificate.py` |
| `RegisterCaCertificateResponse` | `amazon_iot_device_management/models/register_ca_certificate_response.py` |
| `RegisterCaCertificateErrorBody` | `amazon_iot_device_management/errors/register_ca_certificate_error.py` |

### client.cacertificate_api.update_ca_certificate

- **Route**: `PUT /cacertificate/{caCertificateId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_ca_certificate(ca_certificate_id: str, body: CacertificateRequest | CacertificateRequestDict, *, new_status: CaCertificateStatusOrStr | None = None, new_auto_registration_status: AutoRegistrationStatusOrStr | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ca_certificate_id`, `body`
- **Params**: `ca_certificate_id` — path `caCertificateId` · `new_status` — query `newStatus` · `new_auto_registration_status` — query `newAutoRegistrationStatus` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateCaCertificateErrorBody]`
- **Error**: `UpdateCaCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CacertificateRequest` | `amazon_iot_device_management/models/cacertificate_request.py` |
| `CacertificateRequestDict` | `amazon_iot_device_management/models/cacertificate_request.py` |
| `CaCertificateStatusOrStr` | `amazon_iot_device_management/models/enums/ca_certificate_status.py` |
| `AutoRegistrationStatusOrStr` | `amazon_iot_device_management/models/enums/auto_registration_status.py` |
| `UpdateCaCertificateErrorBody` | `amazon_iot_device_management/errors/update_ca_certificate_error.py` |

