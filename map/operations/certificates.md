<!-- Generated file — do not edit; regenerated with the SDK. -->

# Certificates — operations

Accessor: `client.certificates` · Source: `amazon_iot_device_management/apis/certificates.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.certificates.create_certificate_from_csr

- **Route**: `POST /certificates`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_certificate_from_csr(body: CertificatesRequest | CertificatesRequestDict, *, set_as_active: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `set_as_active` — query `setAsActive` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreateCertificateFromCsrResponse`
- **Returns (raw)**: `ApiResult[CreateCertificateFromCsrResponse, CreateCertificateFromCsrErrorBody]`
- **Error**: `CreateCertificateFromCsrErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CertificatesRequest` | `amazon_iot_device_management/models/certificates_request.py` |
| `CertificatesRequestDict` | `amazon_iot_device_management/models/certificates_request.py` |
| `CreateCertificateFromCsrResponse` | `amazon_iot_device_management/models/create_certificate_from_csr_response.py` |
| `CreateCertificateFromCsrErrorBody` | `amazon_iot_device_management/errors/create_certificate_from_csr_error.py` |

### client.certificates.delete_certificate

- **Route**: `DELETE /certificates/{certificateId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_certificate(certificate_id: str, *, force_delete: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `certificate_id`
- **Params**: `certificate_id` — path `certificateId` · `force_delete` — query `forceDelete` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCertificateErrorBody]`
- **Error**: `DeleteCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486, 487] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCertificateErrorBody` | `amazon_iot_device_management/errors/delete_certificate_error.py` |

### client.certificates.describe_certificate

- **Route**: `GET /certificates/{certificateId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_certificate(certificate_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `certificate_id`
- **Params**: `certificate_id` — path `certificateId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeCertificateResponse`
- **Returns (raw)**: `ApiResult[DescribeCertificateResponse, DescribeCertificateErrorBody]`
- **Error**: `DescribeCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeCertificateResponse` | `amazon_iot_device_management/models/describe_certificate_response.py` |
| `DescribeCertificateErrorBody` | `amazon_iot_device_management/errors/describe_certificate_error.py` |

### client.certificates.list_certificates

- **Route**: `GET /certificates`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_certificates(*, page_size: int | None = None, marker: str | None = None, is_ascending_order: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page_size` — query `pageSize` · `marker` — query · `is_ascending_order` — query `isAscendingOrder` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListCertificatesResponse`
- **Returns (raw)**: `ApiResult[ListCertificatesResponse, ListCertificatesErrorBody]`
- **Error**: `ListCertificatesErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCertificatesResponse` | `amazon_iot_device_management/models/list_certificates_response.py` |
| `ListCertificatesErrorBody` | `amazon_iot_device_management/errors/list_certificates_error.py` |

### client.certificates.update_certificate

- **Route**: `PUT /certificates/{certificateId}#newStatus`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_certificate(certificate_id: str, new_status: CertificateStatusOrStr, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `certificate_id`, `new_status`
- **Params**: `certificate_id` — path `certificateId` · `new_status` — query `newStatus` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateCertificateErrorBody]`
- **Error**: `UpdateCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CertificateStatusOrStr` | `amazon_iot_device_management/models/enums/certificate_status.py` |
| `UpdateCertificateErrorBody` | `amazon_iot_device_management/errors/update_certificate_error.py` |

