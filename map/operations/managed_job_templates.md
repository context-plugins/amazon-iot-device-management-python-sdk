<!-- Generated file — do not edit; regenerated with the SDK. -->

# ManagedJobTemplates — operations

Accessor: `client.managed_job_templates` · Source: `amazon_iot_device_management/apis/managed_job_templates.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.managed_job_templates.describe_managed_job_template

- **Route**: `GET /managed-job-templates/{templateName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_managed_job_template(template_name: str, *, template_version: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_name`
- **Params**: `template_name` — path `templateName` · `template_version` — query `templateVersion` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeManagedJobTemplateResponse`
- **Returns (raw)**: `ApiResult[DescribeManagedJobTemplateResponse, DescribeManagedJobTemplateErrorBody]`
- **Error**: `DescribeManagedJobTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeManagedJobTemplateResponse` | `amazon_iot_device_management/models/describe_managed_job_template_response.py` |
| `DescribeManagedJobTemplateErrorBody` | `amazon_iot_device_management/errors/describe_managed_job_template_error.py` |

### client.managed_job_templates.list_managed_job_templates

- **Route**: `GET /managed-job-templates`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_managed_job_templates(*, template_name: str | None = None, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `template_name` — query `templateName` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListManagedJobTemplatesResponse`
- **Returns (raw)**: `ApiResult[ListManagedJobTemplatesResponse, ListManagedJobTemplatesErrorBody]`
- **Error**: `ListManagedJobTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListManagedJobTemplatesResponse` | `amazon_iot_device_management/models/list_managed_job_templates_response.py` |
| `ListManagedJobTemplatesErrorBody` | `amazon_iot_device_management/errors/list_managed_job_templates_error.py` |

