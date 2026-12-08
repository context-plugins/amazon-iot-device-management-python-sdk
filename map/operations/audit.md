<!-- Generated file — do not edit; regenerated with the SDK. -->

# Audit — operations

Accessor: `client.audit` · Source: `amazon_iot_device_management/apis/audit.py` · 25 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.audit.cancel_audit_mitigation_actions_task

- **Route**: `PUT /audit/mitigationactions/tasks/{taskId}/cancel`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def cancel_audit_mitigation_actions_task(task_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CancelAuditMitigationActionsTaskErrorBody]`
- **Error**: `CancelAuditMitigationActionsTaskErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelAuditMitigationActionsTaskErrorBody` | `amazon_iot_device_management/errors/cancel_audit_mitigation_actions_task_error.py` |

### client.audit.cancel_audit_task

- **Route**: `PUT /audit/tasks/{taskId}/cancel`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def cancel_audit_task(task_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CancelAuditTaskErrorBody]`
- **Error**: `CancelAuditTaskErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelAuditTaskErrorBody` | `amazon_iot_device_management/errors/cancel_audit_task_error.py` |

### client.audit.create_audit_suppression

- **Route**: `POST /audit/suppressions/create`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_audit_suppression(body: AuditSuppressionsCreateRequest | AuditSuppressionsCreateRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CreateAuditSuppressionErrorBody]`
- **Error**: `CreateAuditSuppressionErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditSuppressionsCreateRequest` | `amazon_iot_device_management/models/audit_suppressions_create_request.py` |
| `AuditSuppressionsCreateRequestDict` | `amazon_iot_device_management/models/audit_suppressions_create_request.py` |
| `CreateAuditSuppressionErrorBody` | `amazon_iot_device_management/errors/create_audit_suppression_error.py` |

### client.audit.create_scheduled_audit

- **Route**: `POST /audit/scheduledaudits/{scheduledAuditName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_scheduled_audit(scheduled_audit_name: str, body: AuditScheduledauditsRequest | AuditScheduledauditsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `scheduled_audit_name`, `body`
- **Params**: `scheduled_audit_name` — path `scheduledAuditName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreateScheduledAuditResponse`
- **Returns (raw)**: `ApiResult[CreateScheduledAuditResponse, CreateScheduledAuditErrorBody]`
- **Error**: `CreateScheduledAuditErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditScheduledauditsRequest` | `amazon_iot_device_management/models/audit_scheduledaudits_request.py` |
| `AuditScheduledauditsRequestDict` | `amazon_iot_device_management/models/audit_scheduledaudits_request.py` |
| `CreateScheduledAuditResponse` | `amazon_iot_device_management/models/create_scheduled_audit_response.py` |
| `CreateScheduledAuditErrorBody` | `amazon_iot_device_management/errors/create_scheduled_audit_error.py` |

### client.audit.delete_account_audit_configuration

- **Route**: `DELETE /audit/configuration`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_account_audit_configuration(*, delete_scheduled_audits: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `delete_scheduled_audits` — query `deleteScheduledAudits` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAccountAuditConfigurationErrorBody]`
- **Error**: `DeleteAccountAuditConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAccountAuditConfigurationErrorBody` | `amazon_iot_device_management/errors/delete_account_audit_configuration_error.py` |

### client.audit.delete_audit_suppression

- **Route**: `POST /audit/suppressions/delete`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_audit_suppression(body: AuditSuppressionsDeleteRequest | AuditSuppressionsDeleteRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAuditSuppressionErrorBody]`
- **Error**: `DeleteAuditSuppressionErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditSuppressionsDeleteRequest` | `amazon_iot_device_management/models/audit_suppressions_delete_request.py` |
| `AuditSuppressionsDeleteRequestDict` | `amazon_iot_device_management/models/audit_suppressions_delete_request.py` |
| `DeleteAuditSuppressionErrorBody` | `amazon_iot_device_management/errors/delete_audit_suppression_error.py` |

### client.audit.delete_scheduled_audit

- **Route**: `DELETE /audit/scheduledaudits/{scheduledAuditName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_scheduled_audit(scheduled_audit_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `scheduled_audit_name`
- **Params**: `scheduled_audit_name` — path `scheduledAuditName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteScheduledAuditErrorBody]`
- **Error**: `DeleteScheduledAuditErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteScheduledAuditErrorBody` | `amazon_iot_device_management/errors/delete_scheduled_audit_error.py` |

### client.audit.describe_account_audit_configuration

- **Route**: `GET /audit/configuration`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_account_audit_configuration(*, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeAccountAuditConfigurationResponse`
- **Returns (raw)**: `ApiResult[DescribeAccountAuditConfigurationResponse, DescribeAccountAuditConfigurationErrorBody]`
- **Error**: `DescribeAccountAuditConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeAccountAuditConfigurationResponse` | `amazon_iot_device_management/models/describe_account_audit_configuration_response.py` |
| `DescribeAccountAuditConfigurationErrorBody` | `amazon_iot_device_management/errors/describe_account_audit_configuration_error.py` |

### client.audit.describe_audit_finding

- **Route**: `GET /audit/findings/{findingId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_audit_finding(finding_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `finding_id`
- **Params**: `finding_id` — path `findingId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeAuditFindingResponse`
- **Returns (raw)**: `ApiResult[DescribeAuditFindingResponse, DescribeAuditFindingErrorBody]`
- **Error**: `DescribeAuditFindingErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeAuditFindingResponse` | `amazon_iot_device_management/models/describe_audit_finding_response.py` |
| `DescribeAuditFindingErrorBody` | `amazon_iot_device_management/errors/describe_audit_finding_error.py` |

### client.audit.describe_audit_mitigation_actions_task

- **Route**: `GET /audit/mitigationactions/tasks/{taskId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_audit_mitigation_actions_task(task_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeAuditMitigationActionsTaskResponse`
- **Returns (raw)**: `ApiResult[DescribeAuditMitigationActionsTaskResponse, DescribeAuditMitigationActionsTaskErrorBody]`
- **Error**: `DescribeAuditMitigationActionsTaskErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeAuditMitigationActionsTaskResponse` | `amazon_iot_device_management/models/describe_audit_mitigation_actions_task_response.py` |
| `DescribeAuditMitigationActionsTaskErrorBody` | `amazon_iot_device_management/errors/describe_audit_mitigation_actions_task_error.py` |

### client.audit.describe_audit_suppression

- **Route**: `POST /audit/suppressions/describe`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_audit_suppression(body: AuditSuppressionsDescribeRequest | AuditSuppressionsDescribeRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `DescribeAuditSuppressionResponse`
- **Returns (raw)**: `ApiResult[DescribeAuditSuppressionResponse, DescribeAuditSuppressionErrorBody]`
- **Error**: `DescribeAuditSuppressionErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditSuppressionsDescribeRequest` | `amazon_iot_device_management/models/audit_suppressions_describe_request.py` |
| `AuditSuppressionsDescribeRequestDict` | `amazon_iot_device_management/models/audit_suppressions_describe_request.py` |
| `DescribeAuditSuppressionResponse` | `amazon_iot_device_management/models/describe_audit_suppression_response.py` |
| `DescribeAuditSuppressionErrorBody` | `amazon_iot_device_management/errors/describe_audit_suppression_error.py` |

### client.audit.describe_audit_task

- **Route**: `GET /audit/tasks/{taskId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_audit_task(task_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeAuditTaskResponse`
- **Returns (raw)**: `ApiResult[DescribeAuditTaskResponse, DescribeAuditTaskErrorBody]`
- **Error**: `DescribeAuditTaskErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeAuditTaskResponse` | `amazon_iot_device_management/models/describe_audit_task_response.py` |
| `DescribeAuditTaskErrorBody` | `amazon_iot_device_management/errors/describe_audit_task_error.py` |

### client.audit.describe_scheduled_audit

- **Route**: `GET /audit/scheduledaudits/{scheduledAuditName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_scheduled_audit(scheduled_audit_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `scheduled_audit_name`
- **Params**: `scheduled_audit_name` — path `scheduledAuditName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeScheduledAuditResponse`
- **Returns (raw)**: `ApiResult[DescribeScheduledAuditResponse, DescribeScheduledAuditErrorBody]`
- **Error**: `DescribeScheduledAuditErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeScheduledAuditResponse` | `amazon_iot_device_management/models/describe_scheduled_audit_response.py` |
| `DescribeScheduledAuditErrorBody` | `amazon_iot_device_management/errors/describe_scheduled_audit_error.py` |

### client.audit.list_audit_findings

- **Route**: `POST /audit/findings`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_audit_findings(body: AuditFindingsRequest | AuditFindingsRequestDict, *, max_results: str | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `ListAuditFindingsResponse`
- **Returns (raw)**: `ApiResult[ListAuditFindingsResponse, ListAuditFindingsErrorBody]`
- **Error**: `ListAuditFindingsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditFindingsRequest` | `amazon_iot_device_management/models/audit_findings_request.py` |
| `AuditFindingsRequestDict` | `amazon_iot_device_management/models/audit_findings_request.py` |
| `ListAuditFindingsResponse` | `amazon_iot_device_management/models/list_audit_findings_response.py` |
| `ListAuditFindingsErrorBody` | `amazon_iot_device_management/errors/list_audit_findings_error.py` |

### client.audit.list_audit_mitigation_actions_executions

- **Route**: `GET /audit/mitigationactions/executions#taskId&findingId`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_audit_mitigation_actions_executions(task_id: str, finding_id: str, *, action_status: AuditMitigationActionsExecutionStatusOrStr | None = None, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`, `finding_id`
- **Params**: `task_id` — query `taskId` · `finding_id` — query `findingId` · `action_status` — query `actionStatus` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListAuditMitigationActionsExecutionsResponse`
- **Returns (raw)**: `ApiResult[ListAuditMitigationActionsExecutionsResponse, ListAuditMitigationActionsExecutionsErrorBody]`
- **Error**: `ListAuditMitigationActionsExecutionsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditMitigationActionsExecutionStatusOrStr` | `amazon_iot_device_management/models/enums/audit_mitigation_actions_execution_status.py` |
| `ListAuditMitigationActionsExecutionsResponse` | `amazon_iot_device_management/models/list_audit_mitigation_actions_executions_response.py` |
| `ListAuditMitigationActionsExecutionsErrorBody` | `amazon_iot_device_management/errors/list_audit_mitigation_actions_executions_error.py` |

### client.audit.list_audit_mitigation_actions_tasks

- **Route**: `GET /audit/mitigationactions/tasks#startTime&endTime`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_audit_mitigation_actions_tasks(start_time: RFC3339DateTime, end_time: RFC3339DateTime, *, audit_task_id: str | None = None, finding_id: str | None = None, task_status: AuditMitigationActionsTaskStatusOrStr | None = None, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start_time`, `end_time`
- **Params**: `start_time` — query `startTime` · `end_time` — query `endTime` · `audit_task_id` — query `auditTaskId` · `finding_id` — query `findingId` · `task_status` — query `taskStatus` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListAuditMitigationActionsTasksResponse`
- **Returns (raw)**: `ApiResult[ListAuditMitigationActionsTasksResponse, ListAuditMitigationActionsTasksErrorBody]`
- **Error**: `ListAuditMitigationActionsTasksErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditMitigationActionsTaskStatusOrStr` | `amazon_iot_device_management/models/enums/audit_mitigation_actions_task_status.py` |
| `ListAuditMitigationActionsTasksResponse` | `amazon_iot_device_management/models/list_audit_mitigation_actions_tasks_response.py` |
| `ListAuditMitigationActionsTasksErrorBody` | `amazon_iot_device_management/errors/list_audit_mitigation_actions_tasks_error.py` |

### client.audit.list_audit_suppressions

- **Route**: `POST /audit/suppressions/list`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_audit_suppressions(body: AuditSuppressionsListRequest | AuditSuppressionsListRequestDict, *, max_results: str | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `ListAuditSuppressionsResponse`
- **Returns (raw)**: `ApiResult[ListAuditSuppressionsResponse, ListAuditSuppressionsErrorBody]`
- **Error**: `ListAuditSuppressionsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditSuppressionsListRequest` | `amazon_iot_device_management/models/audit_suppressions_list_request.py` |
| `AuditSuppressionsListRequestDict` | `amazon_iot_device_management/models/audit_suppressions_list_request.py` |
| `ListAuditSuppressionsResponse` | `amazon_iot_device_management/models/list_audit_suppressions_response.py` |
| `ListAuditSuppressionsErrorBody` | `amazon_iot_device_management/errors/list_audit_suppressions_error.py` |

### client.audit.list_audit_tasks

- **Route**: `GET /audit/tasks#startTime&endTime`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_audit_tasks(start_time: RFC3339DateTime, end_time: RFC3339DateTime, *, task_type: AuditTaskTypeOrStr | None = None, task_status: AuditMitigationActionsTaskStatusOrStr | None = None, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start_time`, `end_time`
- **Params**: `start_time` — query `startTime` · `end_time` — query `endTime` · `task_type` — query `taskType` · `task_status` — query `taskStatus` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListAuditTasksResponse`
- **Returns (raw)**: `ApiResult[ListAuditTasksResponse, ListAuditTasksErrorBody]`
- **Error**: `ListAuditTasksErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditTaskTypeOrStr` | `amazon_iot_device_management/models/enums/audit_task_type.py` |
| `AuditMitigationActionsTaskStatusOrStr` | `amazon_iot_device_management/models/enums/audit_mitigation_actions_task_status.py` |
| `ListAuditTasksResponse` | `amazon_iot_device_management/models/list_audit_tasks_response.py` |
| `ListAuditTasksErrorBody` | `amazon_iot_device_management/errors/list_audit_tasks_error.py` |

### client.audit.list_related_resources_for_audit_finding

- **Route**: `GET /audit/relatedResources#findingId`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_related_resources_for_audit_finding(finding_id: str, *, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `finding_id`
- **Params**: `finding_id` — query `findingId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListRelatedResourcesForAuditFindingResponse`
- **Returns (raw)**: `ApiResult[ListRelatedResourcesForAuditFindingResponse, ListRelatedResourcesForAuditFindingErrorBody]`
- **Error**: `ListRelatedResourcesForAuditFindingErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRelatedResourcesForAuditFindingResponse` | `amazon_iot_device_management/models/list_related_resources_for_audit_finding_response.py` |
| `ListRelatedResourcesForAuditFindingErrorBody` | `amazon_iot_device_management/errors/list_related_resources_for_audit_finding_error.py` |

### client.audit.list_scheduled_audits

- **Route**: `GET /audit/scheduledaudits`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_scheduled_audits(*, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListScheduledAuditsResponse`
- **Returns (raw)**: `ApiResult[ListScheduledAuditsResponse, ListScheduledAuditsErrorBody]`
- **Error**: `ListScheduledAuditsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListScheduledAuditsResponse` | `amazon_iot_device_management/models/list_scheduled_audits_response.py` |
| `ListScheduledAuditsErrorBody` | `amazon_iot_device_management/errors/list_scheduled_audits_error.py` |

### client.audit.start_audit_mitigation_actions_task

- **Route**: `POST /audit/mitigationactions/tasks/{taskId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def start_audit_mitigation_actions_task(task_id: str, body: AuditMitigationactionsTasksRequest | AuditMitigationactionsTasksRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`, `body`
- **Params**: `task_id` — path `taskId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `StartAuditMitigationActionsTaskResponse`
- **Returns (raw)**: `ApiResult[StartAuditMitigationActionsTaskResponse, StartAuditMitigationActionsTaskErrorBody]`
- **Error**: `StartAuditMitigationActionsTaskErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditMitigationactionsTasksRequest` | `amazon_iot_device_management/models/audit_mitigationactions_tasks_request.py` |
| `AuditMitigationactionsTasksRequestDict` | `amazon_iot_device_management/models/audit_mitigationactions_tasks_request.py` |
| `StartAuditMitigationActionsTaskResponse` | `amazon_iot_device_management/models/start_audit_mitigation_actions_task_response.py` |
| `StartAuditMitigationActionsTaskErrorBody` | `amazon_iot_device_management/errors/start_audit_mitigation_actions_task_error.py` |

### client.audit.start_on_demand_audit_task

- **Route**: `POST /audit/tasks`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def start_on_demand_audit_task(body: AuditTasksRequest | AuditTasksRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `StartOnDemandAuditTaskResponse`
- **Returns (raw)**: `ApiResult[StartOnDemandAuditTaskResponse, StartOnDemandAuditTaskErrorBody]`
- **Error**: `StartOnDemandAuditTaskErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditTasksRequest` | `amazon_iot_device_management/models/audit_tasks_request.py` |
| `AuditTasksRequestDict` | `amazon_iot_device_management/models/audit_tasks_request.py` |
| `StartOnDemandAuditTaskResponse` | `amazon_iot_device_management/models/start_on_demand_audit_task_response.py` |
| `StartOnDemandAuditTaskErrorBody` | `amazon_iot_device_management/errors/start_on_demand_audit_task_error.py` |

### client.audit.update_account_audit_configuration

- **Route**: `PATCH /audit/configuration`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_account_audit_configuration(body: AuditConfigurationRequest | AuditConfigurationRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateAccountAuditConfigurationErrorBody]`
- **Error**: `UpdateAccountAuditConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditConfigurationRequest` | `amazon_iot_device_management/models/audit_configuration_request.py` |
| `AuditConfigurationRequestDict` | `amazon_iot_device_management/models/audit_configuration_request.py` |
| `UpdateAccountAuditConfigurationErrorBody` | `amazon_iot_device_management/errors/update_account_audit_configuration_error.py` |

### client.audit.update_audit_suppression

- **Route**: `PATCH /audit/suppressions/update`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_audit_suppression(body: AuditSuppressionsUpdateRequest | AuditSuppressionsUpdateRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateAuditSuppressionErrorBody]`
- **Error**: `UpdateAuditSuppressionErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditSuppressionsUpdateRequest` | `amazon_iot_device_management/models/audit_suppressions_update_request.py` |
| `AuditSuppressionsUpdateRequestDict` | `amazon_iot_device_management/models/audit_suppressions_update_request.py` |
| `UpdateAuditSuppressionErrorBody` | `amazon_iot_device_management/errors/update_audit_suppression_error.py` |

### client.audit.update_scheduled_audit

- **Route**: `PATCH /audit/scheduledaudits/{scheduledAuditName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_scheduled_audit(scheduled_audit_name: str, body: AuditScheduledauditsRequestUpdateScheduledAudit | AuditScheduledauditsRequestUpdateScheduledAuditDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `scheduled_audit_name`, `body`
- **Params**: `scheduled_audit_name` — path `scheduledAuditName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `UpdateScheduledAuditResponse`
- **Returns (raw)**: `ApiResult[UpdateScheduledAuditResponse, UpdateScheduledAuditErrorBody]`
- **Error**: `UpdateScheduledAuditErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditScheduledauditsRequestUpdateScheduledAudit` | `amazon_iot_device_management/models/audit_scheduledaudits_request_update_scheduled_audit.py` |
| `AuditScheduledauditsRequestUpdateScheduledAuditDict` | `amazon_iot_device_management/models/audit_scheduledaudits_request_update_scheduled_audit.py` |
| `UpdateScheduledAuditResponse` | `amazon_iot_device_management/models/update_scheduled_audit_response.py` |
| `UpdateScheduledAuditErrorBody` | `amazon_iot_device_management/errors/update_scheduled_audit_error.py` |

