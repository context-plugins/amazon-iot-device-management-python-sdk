<!-- Generated file — do not edit; regenerated with the SDK. -->

# TransferCertificate — operations

Accessor: `client.transfer_certificate` · Source: `amazon_iot_device_management/apis/transfer_certificate.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transfer_certificate.transfer_certificate

- **Route**: `PATCH /transfer-certificate/{certificateId}#targetAwsAccount`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def transfer_certificate(certificate_id: str, target_aws_account: str, body: TransferCertificateTargetAwsAccountRequest | TransferCertificateTargetAwsAccountRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `certificate_id`, `target_aws_account`, `body`
- **Params**: `certificate_id` — path `certificateId` · `target_aws_account` — query `targetAwsAccount` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `TransferCertificateResponse`
- **Returns (raw)**: `ApiResult[TransferCertificateResponse, TransferCertificateErrorBody]`
- **Error**: `TransferCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486, 487] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TransferCertificateTargetAwsAccountRequest` | `amazon_iot_device_management/models/transfer_certificate_target_aws_account_request.py` |
| `TransferCertificateTargetAwsAccountRequestDict` | `amazon_iot_device_management/models/transfer_certificate_target_aws_account_request.py` |
| `TransferCertificateResponse` | `amazon_iot_device_management/models/transfer_certificate_response.py` |
| `TransferCertificateErrorBody` | `amazon_iot_device_management/errors/transfer_certificate_error.py` |

