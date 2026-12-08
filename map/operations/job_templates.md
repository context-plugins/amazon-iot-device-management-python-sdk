<!-- Generated file — do not edit; regenerated with the SDK. -->

# JobTemplates — operations

Accessor: `client.job_templates` · Source: `amazon_iot_device_management/apis/job_templates.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.job_templates.create_job_template

- **Route**: `PUT /job-templates/{jobTemplateId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_job_template(job_template_id: str, body: JobTemplatesRequest | JobTemplatesRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_template_id`, `body`
- **Params**: `job_template_id` — path `jobTemplateId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreateJobTemplateResponse`
- **Returns (raw)**: `ApiResult[CreateJobTemplateResponse, CreateJobTemplateErrorBody]`
- **Error**: `CreateJobTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `JobTemplatesRequest` | `amazon_iot_device_management/models/job_templates_request.py` |
| `JobTemplatesRequestDict` | `amazon_iot_device_management/models/job_templates_request.py` |
| `CreateJobTemplateResponse` | `amazon_iot_device_management/models/create_job_template_response.py` |
| `CreateJobTemplateErrorBody` | `amazon_iot_device_management/errors/create_job_template_error.py` |

### client.job_templates.delete_job_template

- **Route**: `DELETE /job-templates/{jobTemplateId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_job_template(job_template_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_template_id`
- **Params**: `job_template_id` — path `jobTemplateId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteJobTemplateErrorBody]`
- **Error**: `DeleteJobTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteJobTemplateErrorBody` | `amazon_iot_device_management/errors/delete_job_template_error.py` |

### client.job_templates.describe_job_template

- **Route**: `GET /job-templates/{jobTemplateId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_job_template(job_template_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_template_id`
- **Params**: `job_template_id` — path `jobTemplateId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeJobTemplateResponse`
- **Returns (raw)**: `ApiResult[DescribeJobTemplateResponse, DescribeJobTemplateErrorBody]`
- **Error**: `DescribeJobTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeJobTemplateResponse` | `amazon_iot_device_management/models/describe_job_template_response.py` |
| `DescribeJobTemplateErrorBody` | `amazon_iot_device_management/errors/describe_job_template_error.py` |

### client.job_templates.list_job_templates

- **Route**: `GET /job-templates`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_job_templates(*, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListJobTemplatesResponse`
- **Returns (raw)**: `ApiResult[ListJobTemplatesResponse, ListJobTemplatesErrorBody]`
- **Error**: `ListJobTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListJobTemplatesResponse` | `amazon_iot_device_management/models/list_job_templates_response.py` |
| `ListJobTemplatesErrorBody` | `amazon_iot_device_management/errors/list_job_templates_error.py` |

