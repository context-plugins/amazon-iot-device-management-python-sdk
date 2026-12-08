<!-- Generated file — do not edit; regenerated with the SDK. -->

# ThingRegistrationTasks — operations

Accessor: `client.thing_registration_tasks` · Source: `amazon_iot_device_management/apis/thing_registration_tasks.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.thing_registration_tasks.describe_thing_registration_task

- **Route**: `GET /thing-registration-tasks/{taskId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_thing_registration_task(task_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeThingRegistrationTaskResponse`
- **Returns (raw)**: `ApiResult[DescribeThingRegistrationTaskResponse, DescribeThingRegistrationTaskErrorBody]`
- **Error**: `DescribeThingRegistrationTaskErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeThingRegistrationTaskResponse` | `amazon_iot_device_management/models/describe_thing_registration_task_response.py` |
| `DescribeThingRegistrationTaskErrorBody` | `amazon_iot_device_management/errors/describe_thing_registration_task_error.py` |

### client.thing_registration_tasks.list_thing_registration_task_reports

- **Route**: `GET /thing-registration-tasks/{taskId}/reports#reportType`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_thing_registration_task_reports(task_id: str, report_type: ReportTypeOrStr, *, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`, `report_type`
- **Params**: `task_id` — path `taskId` · `report_type` — query `reportType` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListThingRegistrationTaskReportsResponse`
- **Returns (raw)**: `ApiResult[ListThingRegistrationTaskReportsResponse, ListThingRegistrationTaskReportsErrorBody]`
- **Error**: `ListThingRegistrationTaskReportsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReportTypeOrStr` | `amazon_iot_device_management/models/enums/report_type.py` |
| `ListThingRegistrationTaskReportsResponse` | `amazon_iot_device_management/models/list_thing_registration_task_reports_response.py` |
| `ListThingRegistrationTaskReportsErrorBody` | `amazon_iot_device_management/errors/list_thing_registration_task_reports_error.py` |

### client.thing_registration_tasks.list_thing_registration_tasks

- **Route**: `GET /thing-registration-tasks`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_thing_registration_tasks(*, next_token: str | None = None, max_results: int | None = None, status: StatusAwsIoTThingRegistrationTasksApiOrStr | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `status` — query · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListThingRegistrationTasksResponse`
- **Returns (raw)**: `ApiResult[ListThingRegistrationTasksResponse, ListThingRegistrationTasksErrorBody]`
- **Error**: `ListThingRegistrationTasksErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusAwsIoTThingRegistrationTasksApiOrStr` | `amazon_iot_device_management/models/enums/status_aws_io_t_thing_registration_tasks_api.py` |
| `ListThingRegistrationTasksResponse` | `amazon_iot_device_management/models/list_thing_registration_tasks_response.py` |
| `ListThingRegistrationTasksErrorBody` | `amazon_iot_device_management/errors/list_thing_registration_tasks_error.py` |

### client.thing_registration_tasks.start_thing_registration_task

- **Route**: `POST /thing-registration-tasks`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def start_thing_registration_task(body: ThingRegistrationTasksRequest | ThingRegistrationTasksRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `StartThingRegistrationTaskResponse`
- **Returns (raw)**: `ApiResult[StartThingRegistrationTaskResponse, StartThingRegistrationTaskErrorBody]`
- **Error**: `StartThingRegistrationTaskErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingRegistrationTasksRequest` | `amazon_iot_device_management/models/thing_registration_tasks_request.py` |
| `ThingRegistrationTasksRequestDict` | `amazon_iot_device_management/models/thing_registration_tasks_request.py` |
| `StartThingRegistrationTaskResponse` | `amazon_iot_device_management/models/start_thing_registration_task_response.py` |
| `StartThingRegistrationTaskErrorBody` | `amazon_iot_device_management/errors/start_thing_registration_task_error.py` |

### client.thing_registration_tasks.stop_thing_registration_task

- **Route**: `PUT /thing-registration-tasks/{taskId}/cancel`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def stop_thing_registration_task(task_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopThingRegistrationTaskErrorBody]`
- **Error**: `StopThingRegistrationTaskErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopThingRegistrationTaskErrorBody` | `amazon_iot_device_management/errors/stop_thing_registration_task_error.py` |

