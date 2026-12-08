<!-- Generated file — do not edit; regenerated with the SDK. -->

# CertificateApi — operations

Accessor: `client.certificate_api` · Source: `amazon_iot_device_management/apis/certificate_api.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.certificate_api.register_certificate

- **Route**: `POST /certificate/register`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def register_certificate(body: CertificateRegisterRequest | CertificateRegisterRequestDict, *, set_as_active: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `set_as_active` — query `setAsActive` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `RegisterCertificateResponse`
- **Returns (raw)**: `ApiResult[RegisterCertificateResponse, RegisterCertificateErrorBody]`
- **Error**: `RegisterCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486, 487, 488] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CertificateRegisterRequest` | `amazon_iot_device_management/models/certificate_register_request.py` |
| `CertificateRegisterRequestDict` | `amazon_iot_device_management/models/certificate_register_request.py` |
| `RegisterCertificateResponse` | `amazon_iot_device_management/models/register_certificate_response.py` |
| `RegisterCertificateErrorBody` | `amazon_iot_device_management/errors/register_certificate_error.py` |

### client.certificate_api.register_certificate_without_ca

- **Route**: `POST /certificate/register-no-ca`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def register_certificate_without_ca(body: CertificateRegisterNoCaRequest | CertificateRegisterNoCaRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `RegisterCertificateWithoutCaResponse`
- **Returns (raw)**: `ApiResult[RegisterCertificateWithoutCaResponse, RegisterCertificateWithoutCaErrorBody]`
- **Error**: `RegisterCertificateWithoutCaErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486, 487] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CertificateRegisterNoCaRequest` | `amazon_iot_device_management/models/certificate_register_no_ca_request.py` |
| `CertificateRegisterNoCaRequestDict` | `amazon_iot_device_management/models/certificate_register_no_ca_request.py` |
| `RegisterCertificateWithoutCaResponse` | `amazon_iot_device_management/models/register_certificate_without_ca_response.py` |
| `RegisterCertificateWithoutCaErrorBody` | `amazon_iot_device_management/errors/register_certificate_without_ca_error.py` |

