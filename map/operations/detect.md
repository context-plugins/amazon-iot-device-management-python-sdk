<!-- Generated file — do not edit; regenerated with the SDK. -->

# Detect — operations

Accessor: `client.detect` · Source: `amazon_iot_device_management/apis/detect.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.detect.cancel_detect_mitigation_actions_task

- **Route**: `PUT /detect/mitigationactions/tasks/{taskId}/cancel`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def cancel_detect_mitigation_actions_task(task_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CancelDetectMitigationActionsTaskErrorBody]`
- **Error**: `CancelDetectMitigationActionsTaskErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelDetectMitigationActionsTaskErrorBody` | `amazon_iot_device_management/errors/cancel_detect_mitigation_actions_task_error.py` |

### client.detect.describe_detect_mitigation_actions_task

- **Route**: `GET /detect/mitigationactions/tasks/{taskId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_detect_mitigation_actions_task(task_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeDetectMitigationActionsTaskResponse`
- **Returns (raw)**: `ApiResult[DescribeDetectMitigationActionsTaskResponse, DescribeDetectMitigationActionsTaskErrorBody]`
- **Error**: `DescribeDetectMitigationActionsTaskErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDetectMitigationActionsTaskResponse` | `amazon_iot_device_management/models/describe_detect_mitigation_actions_task_response.py` |
| `DescribeDetectMitigationActionsTaskErrorBody` | `amazon_iot_device_management/errors/describe_detect_mitigation_actions_task_error.py` |

### client.detect.list_detect_mitigation_actions_executions

- **Route**: `GET /detect/mitigationactions/executions`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_detect_mitigation_actions_executions(*, task_id: str | None = None, violation_id: str | None = None, thing_name: str | None = None, start_time: RFC3339DateTime | None = None, end_time: RFC3339DateTime | None = None, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `task_id` — query `taskId` · `violation_id` — query `violationId` · `thing_name` — query `thingName` · `start_time` — query `startTime` · `end_time` — query `endTime` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListDetectMitigationActionsExecutionsResponse`
- **Returns (raw)**: `ApiResult[ListDetectMitigationActionsExecutionsResponse, ListDetectMitigationActionsExecutionsErrorBody]`
- **Error**: `ListDetectMitigationActionsExecutionsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDetectMitigationActionsExecutionsResponse` | `amazon_iot_device_management/models/list_detect_mitigation_actions_executions_response.py` |
| `ListDetectMitigationActionsExecutionsErrorBody` | `amazon_iot_device_management/errors/list_detect_mitigation_actions_executions_error.py` |

### client.detect.list_detect_mitigation_actions_tasks

- **Route**: `GET /detect/mitigationactions/tasks#startTime&endTime`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_detect_mitigation_actions_tasks(start_time: RFC3339DateTime, end_time: RFC3339DateTime, *, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start_time`, `end_time`
- **Params**: `start_time` — query `startTime` · `end_time` — query `endTime` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListDetectMitigationActionsTasksResponse`
- **Returns (raw)**: `ApiResult[ListDetectMitigationActionsTasksResponse, ListDetectMitigationActionsTasksErrorBody]`
- **Error**: `ListDetectMitigationActionsTasksErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDetectMitigationActionsTasksResponse` | `amazon_iot_device_management/models/list_detect_mitigation_actions_tasks_response.py` |
| `ListDetectMitigationActionsTasksErrorBody` | `amazon_iot_device_management/errors/list_detect_mitigation_actions_tasks_error.py` |

### client.detect.start_detect_mitigation_actions_task

- **Route**: `PUT /detect/mitigationactions/tasks/{taskId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def start_detect_mitigation_actions_task(task_id: str, body: DetectMitigationactionsTasksRequest | DetectMitigationactionsTasksRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`, `body`
- **Params**: `task_id` — path `taskId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `StartDetectMitigationActionsTaskResponse`
- **Returns (raw)**: `ApiResult[StartDetectMitigationActionsTaskResponse, StartDetectMitigationActionsTaskErrorBody]`
- **Error**: `StartDetectMitigationActionsTaskErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectMitigationactionsTasksRequest` | `amazon_iot_device_management/models/detect_mitigationactions_tasks_request.py` |
| `DetectMitigationactionsTasksRequestDict` | `amazon_iot_device_management/models/detect_mitigationactions_tasks_request.py` |
| `StartDetectMitigationActionsTaskResponse` | `amazon_iot_device_management/models/start_detect_mitigation_actions_task_response.py` |
| `StartDetectMitigationActionsTaskErrorBody` | `amazon_iot_device_management/errors/start_detect_mitigation_actions_task_error.py` |

