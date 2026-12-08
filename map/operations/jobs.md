<!-- Generated file — do not edit; regenerated with the SDK. -->

# Jobs — operations

Accessor: `client.jobs` · Source: `amazon_iot_device_management/apis/jobs.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.jobs.associate_targets_with_job

- **Route**: `POST /jobs/{jobId}/targets`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def associate_targets_with_job(job_id: str, body: JobsTargetsRequest | JobsTargetsRequestDict, *, namespace_id: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`, `body`
- **Params**: `job_id` — path `jobId` · `namespace_id` — query `namespaceId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `AssociateTargetsWithJobResponse`
- **Returns (raw)**: `ApiResult[AssociateTargetsWithJobResponse, AssociateTargetsWithJobErrorBody]`
- **Error**: `AssociateTargetsWithJobErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `JobsTargetsRequest` | `amazon_iot_device_management/models/jobs_targets_request.py` |
| `JobsTargetsRequestDict` | `amazon_iot_device_management/models/jobs_targets_request.py` |
| `AssociateTargetsWithJobResponse` | `amazon_iot_device_management/models/associate_targets_with_job_response.py` |
| `AssociateTargetsWithJobErrorBody` | `amazon_iot_device_management/errors/associate_targets_with_job_error.py` |

### client.jobs.cancel_job

- **Route**: `PUT /jobs/{jobId}/cancel`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def cancel_job(job_id: str, body: JobsCancelRequest | JobsCancelRequestDict, *, force: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`, `body`
- **Params**: `job_id` — path `jobId` · `force` — query · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CancelJobResponse`
- **Returns (raw)**: `ApiResult[CancelJobResponse, CancelJobErrorBody]`
- **Error**: `CancelJobErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `JobsCancelRequest` | `amazon_iot_device_management/models/jobs_cancel_request.py` |
| `JobsCancelRequestDict` | `amazon_iot_device_management/models/jobs_cancel_request.py` |
| `CancelJobResponse` | `amazon_iot_device_management/models/cancel_job_response.py` |
| `CancelJobErrorBody` | `amazon_iot_device_management/errors/cancel_job_error.py` |

### client.jobs.create_job

- **Route**: `PUT /jobs/{jobId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_job(job_id: str, body: JobsRequest | JobsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`, `body`
- **Params**: `job_id` — path `jobId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreateJobResponse`
- **Returns (raw)**: `ApiResult[CreateJobResponse, CreateJobErrorBody]`
- **Error**: `CreateJobErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `JobsRequest` | `amazon_iot_device_management/models/jobs_request.py` |
| `JobsRequestDict` | `amazon_iot_device_management/models/jobs_request.py` |
| `CreateJobResponse` | `amazon_iot_device_management/models/create_job_response.py` |
| `CreateJobErrorBody` | `amazon_iot_device_management/errors/create_job_error.py` |

### client.jobs.delete_job

- **Route**: `DELETE /jobs/{jobId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_job(job_id: str, *, force: bool | None = None, namespace_id: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId` · `force` — query · `namespace_id` — query `namespaceId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteJobErrorBody]`
- **Error**: `DeleteJobErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteJobErrorBody` | `amazon_iot_device_management/errors/delete_job_error.py` |

### client.jobs.describe_job

- **Route**: `GET /jobs/{jobId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_job(job_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeJobResponse`
- **Returns (raw)**: `ApiResult[DescribeJobResponse, DescribeJobErrorBody]`
- **Error**: `DescribeJobErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeJobResponse` | `amazon_iot_device_management/models/describe_job_response.py` |
| `DescribeJobErrorBody` | `amazon_iot_device_management/errors/describe_job_error.py` |

### client.jobs.get_job_document

- **Route**: `GET /jobs/{jobId}/job-document`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def get_job_document(job_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `GetJobDocumentResponse`
- **Returns (raw)**: `ApiResult[GetJobDocumentResponse, GetJobDocumentErrorBody]`
- **Error**: `GetJobDocumentErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetJobDocumentResponse` | `amazon_iot_device_management/models/get_job_document_response.py` |
| `GetJobDocumentErrorBody` | `amazon_iot_device_management/errors/get_job_document_error.py` |

### client.jobs.list_job_executions_for_job

- **Route**: `GET /jobs/{jobId}/things`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_job_executions_for_job(job_id: str, *, status: JobExecutionStatusOrStr | None = None, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId` · `status` — query · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListJobExecutionsForJobResponse`
- **Returns (raw)**: `ApiResult[ListJobExecutionsForJobResponse, ListJobExecutionsForJobErrorBody]`
- **Error**: `ListJobExecutionsForJobErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `JobExecutionStatusOrStr` | `amazon_iot_device_management/models/enums/job_execution_status.py` |
| `ListJobExecutionsForJobResponse` | `amazon_iot_device_management/models/list_job_executions_for_job_response.py` |
| `ListJobExecutionsForJobErrorBody` | `amazon_iot_device_management/errors/list_job_executions_for_job_error.py` |

### client.jobs.list_jobs

- **Route**: `GET /jobs`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_jobs(*, status: JobStatusOrStr | None = None, target_selection: TargetSelectionOrStr | None = None, max_results: int | None = None, next_token: str | None = None, thing_group_name: str | None = None, thing_group_id: str | None = None, namespace_id: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `status` — query · `target_selection` — query `targetSelection` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `thing_group_name` — query `thingGroupName` · `thing_group_id` — query `thingGroupId` · `namespace_id` — query `namespaceId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListJobsResponse`
- **Returns (raw)**: `ApiResult[ListJobsResponse, ListJobsErrorBody]`
- **Error**: `ListJobsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `JobStatusOrStr` | `amazon_iot_device_management/models/enums/job_status.py` |
| `TargetSelectionOrStr` | `amazon_iot_device_management/models/enums/target_selection.py` |
| `ListJobsResponse` | `amazon_iot_device_management/models/list_jobs_response.py` |
| `ListJobsErrorBody` | `amazon_iot_device_management/errors/list_jobs_error.py` |

### client.jobs.update_job

- **Route**: `PATCH /jobs/{jobId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_job(job_id: str, body: JobsRequestUpdateJob | JobsRequestUpdateJobDict, *, namespace_id: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`, `body`
- **Params**: `job_id` — path `jobId` · `namespace_id` — query `namespaceId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateJobErrorBody]`
- **Error**: `UpdateJobErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `JobsRequestUpdateJob` | `amazon_iot_device_management/models/jobs_request_update_job.py` |
| `JobsRequestUpdateJobDict` | `amazon_iot_device_management/models/jobs_request_update_job.py` |
| `UpdateJobErrorBody` | `amazon_iot_device_management/errors/update_job_error.py` |

