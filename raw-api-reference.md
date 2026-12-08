# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonIotDeviceManagementClient](amazon_iot_device_management/client.py)

## AcceptCertificateTransfer

> Source: [AcceptCertificateTransfer](amazon_iot_device_management/apis/accept_certificate_transfer.py)

<details>
<summary><code>def accept_certificate_transfer(certificate_id: str, *, set_as_active: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AcceptCertificateTransferErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts a pending certificate transfer. The default state of the certificate is INACTIVE.

To check for pending certificate transfers, call ListCertificates to enumerate your certificates.

Requires permission to access the AcceptCertificateTransfer action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.accept_certificate_transfer.with_raw_response.accept_certificate_transfer("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptCertificateTransferErrorBody
```

**Async**

```python
result = await async_client.accept_certificate_transfer.with_raw_response.accept_certificate_transfer(
    "some example string"
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptCertificateTransferErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>certificate_id</code> | <code>str</code> | The ID of the certificate. (The last part of the certificate ARN contains the certificate ID.) |
| <code>set_as_active</code> | <code>bool \| None</code> | Specifies whether the certificate is active.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [AcceptCertificateTransferErrorBody](amazon_iot_device_management/errors/accept_certificate_transfer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AcceptCertificateTransferErrorBody](amazon_iot_device_management/errors/accept_certificate_transfer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ActiveViolations

> Source: [ActiveViolations](amazon_iot_device_management/apis/active_violations.py)

<details>
<summary><code>def list_active_violations(*, thing_name: str | None = None, security_profile_name: str | None = None, behavior_criteria_type: BehaviorCriteriaTypeOrStr | None = None, list_suppressed_alerts: bool | None = None, verification_state: VerificationStateOrStr | None = None, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListActiveViolationsResponse, ListActiveViolationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the active violations for a given Device Defender security profile.

Requires permission to access the ListActiveViolations action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.active_violations.with_raw_response.list_active_violations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListActiveViolationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListActiveViolationsErrorBody
```

**Async**

```python
result = await async_client.active_violations.with_raw_response.list_active_violations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListActiveViolationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListActiveViolationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_name</code> | <code>str \| None</code> | The name of the thing whose active violations are listed.<br>**Default**: <code>None</code> |
| <code>security_profile_name</code> | <code>str \| None</code> | The name of the Device Defender security profile for which violations are listed.<br>**Default**: <code>None</code> |
| <code>behavior_criteria_type</code> | <code>[BehaviorCriteriaTypeOrStr](amazon_iot_device_management/models/enums/behavior_criteria_type.py) \| None</code> | The criteria for a behavior.<br>**Default**: <code>None</code> |
| <code>list_suppressed_alerts</code> | <code>bool \| None</code> | A list of all suppressed alerts.<br>**Default**: <code>None</code> |
| <code>verification_state</code> | <code>[VerificationStateOrStr](amazon_iot_device_management/models/enums/verification_state.py) \| None</code> | The verification state of the violation (detect alarm).<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListActiveViolationsResponse](amazon_iot_device_management/models/list_active_violations_response.py), [ListActiveViolationsErrorBody](amazon_iot_device_management/errors/list_active_violations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListActiveViolationsResponse](amazon_iot_device_management/models/list_active_violations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListActiveViolationsErrorBody](amazon_iot_device_management/errors/list_active_violations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AttachedPolicies

> Source: [AttachedPolicies](amazon_iot_device_management/apis/attached_policies.py)

<details>
<summary><code>def list_attached_policies(target: str, *, recursive: bool | None = None, marker: str | None = None, page_size: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAttachedPoliciesResponse, ListAttachedPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the policies attached to the specified thing group.

Requires permission to access the ListAttachedPolicies action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.attached_policies.with_raw_response.list_attached_policies("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAttachedPoliciesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAttachedPoliciesErrorBody
```

**Async**

```python
result = await async_client.attached_policies.with_raw_response.list_attached_policies("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAttachedPoliciesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAttachedPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>target</code> | <code>str</code> | The group or principal for which the policies will be listed. Valid principals are CertificateArn (arn:aws:iot:<i>region</i>:<i>accountId</i>:cert/<i>certificateId</i>), thingGroupArn (arn:aws:iot:<i>region</i>:<i>accountId</i>:thinggroup/<i>groupName</i>) and CognitoId (<i>region</i>:<i>id</i>). |
| <code>recursive</code> | <code>bool \| None</code> | When true, recursively list attached policies.<br>**Default**: <code>None</code> |
| <code>marker</code> | <code>str \| None</code> | The token to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>page_size</code> | <code>int \| None</code> | The maximum number of results to be returned per request.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListAttachedPoliciesResponse](amazon_iot_device_management/models/list_attached_policies_response.py), [ListAttachedPoliciesErrorBody](amazon_iot_device_management/errors/list_attached_policies_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAttachedPoliciesResponse](amazon_iot_device_management/models/list_attached_policies_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAttachedPoliciesErrorBody](amazon_iot_device_management/errors/list_attached_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Audit

> Source: [Audit](amazon_iot_device_management/apis/audit.py)

<details>
<summary><code>def cancel_audit_mitigation_actions_task(task_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], CancelAuditMitigationActionsTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a mitigation action task that is in progress. If the task is not in progress, an InvalidRequestException occurs.

Requires permission to access the CancelAuditMitigationActionsTask action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.cancel_audit_mitigation_actions_task("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelAuditMitigationActionsTaskErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.cancel_audit_mitigation_actions_task("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelAuditMitigationActionsTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>str</code> | The unique identifier for the task that you want to cancel. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [CancelAuditMitigationActionsTaskErrorBody](amazon_iot_device_management/errors/cancel_audit_mitigation_actions_task_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[CancelAuditMitigationActionsTaskErrorBody](amazon_iot_device_management/errors/cancel_audit_mitigation_actions_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def cancel_audit_task(task_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], CancelAuditTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels an audit that is in progress. The audit can be either scheduled or on demand. If the audit isn't in progress, an "InvalidRequestException" occurs.

Requires permission to access the CancelAuditTask action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.cancel_audit_task("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelAuditTaskErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.cancel_audit_task("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelAuditTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>str</code> | The ID of the audit you want to cancel. You can only cancel an audit that is "IN_PROGRESS". |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [CancelAuditTaskErrorBody](amazon_iot_device_management/errors/cancel_audit_task_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[CancelAuditTaskErrorBody](amazon_iot_device_management/errors/cancel_audit_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_audit_suppression(body: AuditSuppressionsCreateRequest | AuditSuppressionsCreateRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], CreateAuditSuppressionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Device Defender audit suppression.

Requires permission to access the CreateAuditSuppression action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.create_audit_suppression(
    AuditSuppressionsCreateRequest(
        check_name="some example string",
        resource_identifier=ResourceIdentifier(),
        client_request_token="some example string",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAuditSuppressionErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.create_audit_suppression(
    AuditSuppressionsCreateRequest(
        check_name="some example string",
        resource_identifier=ResourceIdentifier(),
        client_request_token="some example string",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAuditSuppressionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AuditSuppressionsCreateRequest](amazon_iot_device_management/models/audit_suppressions_create_request.py) \| [AuditSuppressionsCreateRequestDict](amazon_iot_device_management/models/audit_suppressions_create_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [CreateAuditSuppressionErrorBody](amazon_iot_device_management/errors/create_audit_suppression_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[CreateAuditSuppressionErrorBody](amazon_iot_device_management/errors/create_audit_suppression_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_scheduled_audit(scheduled_audit_name: str, body: AuditScheduledauditsRequest | AuditScheduledauditsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateScheduledAuditResponse, CreateScheduledAuditErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a scheduled audit that is run at a specified time interval.

Requires permission to access the CreateScheduledAudit action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.create_scheduled_audit(
    "some example string",
    AuditScheduledauditsRequest(frequency=Frequency.DAILY, target_check_names=["some example string"]),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateScheduledAuditResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateScheduledAuditErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.create_scheduled_audit(
    "some example string",
    AuditScheduledauditsRequest(frequency=Frequency.DAILY, target_check_names=["some example string"]),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateScheduledAuditResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateScheduledAuditErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>scheduled_audit_name</code> | <code>str</code> | The name you want to give to the scheduled audit. (Max. 128 chars) |
| <code>body</code> | <code>[AuditScheduledauditsRequest](amazon_iot_device_management/models/audit_scheduledaudits_request.py) \| [AuditScheduledauditsRequestDict](amazon_iot_device_management/models/audit_scheduledaudits_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateScheduledAuditResponse](amazon_iot_device_management/models/create_scheduled_audit_response.py), [CreateScheduledAuditErrorBody](amazon_iot_device_management/errors/create_scheduled_audit_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateScheduledAuditResponse](amazon_iot_device_management/models/create_scheduled_audit_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateScheduledAuditErrorBody](amazon_iot_device_management/errors/create_scheduled_audit_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_account_audit_configuration(*, delete_scheduled_audits: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteAccountAuditConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Restores the default settings for Device Defender audits for this account. Any configuration data you entered is deleted and all audit checks are reset to disabled.

Requires permission to access the DeleteAccountAuditConfiguration action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.delete_account_audit_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccountAuditConfigurationErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.delete_account_audit_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccountAuditConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>delete_scheduled_audits</code> | <code>bool \| None</code> | If true, all scheduled audits are deleted.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteAccountAuditConfigurationErrorBody](amazon_iot_device_management/errors/delete_account_audit_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAccountAuditConfigurationErrorBody](amazon_iot_device_management/errors/delete_account_audit_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_audit_suppression(body: AuditSuppressionsDeleteRequest | AuditSuppressionsDeleteRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteAuditSuppressionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Device Defender audit suppression.

Requires permission to access the DeleteAuditSuppression action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.delete_audit_suppression(
    AuditSuppressionsDeleteRequest(check_name="some example string", resource_identifier=ResourceIdentifier())
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAuditSuppressionErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.delete_audit_suppression(
    AuditSuppressionsDeleteRequest(check_name="some example string", resource_identifier=ResourceIdentifier())
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAuditSuppressionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AuditSuppressionsDeleteRequest](amazon_iot_device_management/models/audit_suppressions_delete_request.py) \| [AuditSuppressionsDeleteRequestDict](amazon_iot_device_management/models/audit_suppressions_delete_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteAuditSuppressionErrorBody](amazon_iot_device_management/errors/delete_audit_suppression_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAuditSuppressionErrorBody](amazon_iot_device_management/errors/delete_audit_suppression_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_scheduled_audit(scheduled_audit_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteScheduledAuditErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a scheduled audit.

Requires permission to access the DeleteScheduledAudit action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.delete_scheduled_audit("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteScheduledAuditErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.delete_scheduled_audit("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteScheduledAuditErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>scheduled_audit_name</code> | <code>str</code> | The name of the scheduled audit you want to delete. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteScheduledAuditErrorBody](amazon_iot_device_management/errors/delete_scheduled_audit_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteScheduledAuditErrorBody](amazon_iot_device_management/errors/delete_scheduled_audit_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_account_audit_configuration(*, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeAccountAuditConfigurationResponse, DescribeAccountAuditConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the Device Defender audit settings for this account. Settings include how audit notifications are sent and which audit checks are enabled or disabled.

Requires permission to access the DescribeAccountAuditConfiguration action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.describe_account_audit_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeAccountAuditConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAccountAuditConfigurationErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.describe_account_audit_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeAccountAuditConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAccountAuditConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeAccountAuditConfigurationResponse](amazon_iot_device_management/models/describe_account_audit_configuration_response.py), [DescribeAccountAuditConfigurationErrorBody](amazon_iot_device_management/errors/describe_account_audit_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeAccountAuditConfigurationResponse](amazon_iot_device_management/models/describe_account_audit_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeAccountAuditConfigurationErrorBody](amazon_iot_device_management/errors/describe_account_audit_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_audit_finding(finding_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeAuditFindingResponse, DescribeAuditFindingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a single audit finding. Properties include the reason for noncompliance, the severity of the issue, and the start time when the audit that returned the finding.

Requires permission to access the DescribeAuditFinding action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.describe_audit_finding("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeAuditFindingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAuditFindingErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.describe_audit_finding("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeAuditFindingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAuditFindingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>finding_id</code> | <code>str</code> | A unique identifier for a single audit finding. You can use this identifier to apply mitigation actions to the finding. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeAuditFindingResponse](amazon_iot_device_management/models/describe_audit_finding_response.py), [DescribeAuditFindingErrorBody](amazon_iot_device_management/errors/describe_audit_finding_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeAuditFindingResponse](amazon_iot_device_management/models/describe_audit_finding_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeAuditFindingErrorBody](amazon_iot_device_management/errors/describe_audit_finding_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_audit_mitigation_actions_task(task_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeAuditMitigationActionsTaskResponse, DescribeAuditMitigationActionsTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about an audit mitigation task that is used to apply mitigation actions to a set of audit findings. Properties include the actions being applied, the audit checks to which they're being applied, the task status, and aggregated task statistics.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.describe_audit_mitigation_actions_task("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeAuditMitigationActionsTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAuditMitigationActionsTaskErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.describe_audit_mitigation_actions_task("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeAuditMitigationActionsTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAuditMitigationActionsTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>str</code> | The unique identifier for the audit mitigation task. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeAuditMitigationActionsTaskResponse](amazon_iot_device_management/models/describe_audit_mitigation_actions_task_response.py), [DescribeAuditMitigationActionsTaskErrorBody](amazon_iot_device_management/errors/describe_audit_mitigation_actions_task_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeAuditMitigationActionsTaskResponse](amazon_iot_device_management/models/describe_audit_mitigation_actions_task_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeAuditMitigationActionsTaskErrorBody](amazon_iot_device_management/errors/describe_audit_mitigation_actions_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_audit_suppression(body: AuditSuppressionsDescribeRequest | AuditSuppressionsDescribeRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeAuditSuppressionResponse, DescribeAuditSuppressionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a Device Defender audit suppression.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.describe_audit_suppression(
    AuditSuppressionsDescribeRequest(check_name="some example string", resource_identifier=ResourceIdentifier())
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeAuditSuppressionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAuditSuppressionErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.describe_audit_suppression(
    AuditSuppressionsDescribeRequest(check_name="some example string", resource_identifier=ResourceIdentifier())
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeAuditSuppressionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAuditSuppressionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AuditSuppressionsDescribeRequest](amazon_iot_device_management/models/audit_suppressions_describe_request.py) \| [AuditSuppressionsDescribeRequestDict](amazon_iot_device_management/models/audit_suppressions_describe_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeAuditSuppressionResponse](amazon_iot_device_management/models/describe_audit_suppression_response.py), [DescribeAuditSuppressionErrorBody](amazon_iot_device_management/errors/describe_audit_suppression_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeAuditSuppressionResponse](amazon_iot_device_management/models/describe_audit_suppression_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeAuditSuppressionErrorBody](amazon_iot_device_management/errors/describe_audit_suppression_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_audit_task(task_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeAuditTaskResponse, DescribeAuditTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a Device Defender audit.

Requires permission to access the DescribeAuditTask action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.describe_audit_task("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeAuditTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAuditTaskErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.describe_audit_task("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeAuditTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAuditTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>str</code> | The ID of the audit whose information you want to get. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeAuditTaskResponse](amazon_iot_device_management/models/describe_audit_task_response.py), [DescribeAuditTaskErrorBody](amazon_iot_device_management/errors/describe_audit_task_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeAuditTaskResponse](amazon_iot_device_management/models/describe_audit_task_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeAuditTaskErrorBody](amazon_iot_device_management/errors/describe_audit_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_scheduled_audit(scheduled_audit_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeScheduledAuditResponse, DescribeScheduledAuditErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a scheduled audit.

Requires permission to access the DescribeScheduledAudit action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.describe_scheduled_audit("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeScheduledAuditResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeScheduledAuditErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.describe_scheduled_audit("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeScheduledAuditResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeScheduledAuditErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>scheduled_audit_name</code> | <code>str</code> | The name of the scheduled audit whose information you want to get. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeScheduledAuditResponse](amazon_iot_device_management/models/describe_scheduled_audit_response.py), [DescribeScheduledAuditErrorBody](amazon_iot_device_management/errors/describe_scheduled_audit_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeScheduledAuditResponse](amazon_iot_device_management/models/describe_scheduled_audit_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeScheduledAuditErrorBody](amazon_iot_device_management/errors/describe_scheduled_audit_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_audit_findings(body: AuditFindingsRequest | AuditFindingsRequestDict, *, max_results: str | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAuditFindingsResponse, ListAuditFindingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the findings (results) of a Device Defender audit or of the audits performed during a specified time period. (Findings are retained for 90 days.)

Requires permission to access the ListAuditFindings action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.list_audit_findings(AuditFindingsRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAuditFindingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAuditFindingsErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.list_audit_findings(AuditFindingsRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAuditFindingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAuditFindingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AuditFindingsRequest](amazon_iot_device_management/models/audit_findings_request.py) \| [AuditFindingsRequestDict](amazon_iot_device_management/models/audit_findings_request.py)</code> | The request body. |
| <code>max_results</code> | <code>str \| None</code> | Pagination limit<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Pagination token<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListAuditFindingsResponse](amazon_iot_device_management/models/list_audit_findings_response.py), [ListAuditFindingsErrorBody](amazon_iot_device_management/errors/list_audit_findings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAuditFindingsResponse](amazon_iot_device_management/models/list_audit_findings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAuditFindingsErrorBody](amazon_iot_device_management/errors/list_audit_findings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_audit_mitigation_actions_executions(task_id: str, finding_id: str, *, action_status: AuditMitigationActionsExecutionStatusOrStr | None = None, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAuditMitigationActionsExecutionsResponse, ListAuditMitigationActionsExecutionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the status of audit mitigation action tasks that were executed.

Requires permission to access the ListAuditMitigationActionsExecutions action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.list_audit_mitigation_actions_executions(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAuditMitigationActionsExecutionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAuditMitigationActionsExecutionsErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.list_audit_mitigation_actions_executions(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAuditMitigationActionsExecutionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAuditMitigationActionsExecutionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>str</code> | Specify this filter to limit results to actions for a specific audit mitigation actions task. |
| <code>finding_id</code> | <code>str</code> | Specify this filter to limit results to those that were applied to a specific audit finding. |
| <code>action_status</code> | <code>[AuditMitigationActionsExecutionStatusOrStr](amazon_iot_device_management/models/enums/audit_mitigation_actions_execution_status.py) \| None</code> | Specify this filter to limit results to those with a specific status.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time. The default is 25.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListAuditMitigationActionsExecutionsResponse](amazon_iot_device_management/models/list_audit_mitigation_actions_executions_response.py), [ListAuditMitigationActionsExecutionsErrorBody](amazon_iot_device_management/errors/list_audit_mitigation_actions_executions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAuditMitigationActionsExecutionsResponse](amazon_iot_device_management/models/list_audit_mitigation_actions_executions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAuditMitigationActionsExecutionsErrorBody](amazon_iot_device_management/errors/list_audit_mitigation_actions_executions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_audit_mitigation_actions_tasks(start_time: RFC3339DateTime, end_time: RFC3339DateTime, *, audit_task_id: str | None = None, finding_id: str | None = None, task_status: AuditMitigationActionsTaskStatusOrStr | None = None, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAuditMitigationActionsTasksResponse, ListAuditMitigationActionsTasksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of audit mitigation action tasks that match the specified filters.

Requires permission to access the ListAuditMitigationActionsTasks action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.list_audit_mitigation_actions_tasks(
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc), datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAuditMitigationActionsTasksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAuditMitigationActionsTasksErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.list_audit_mitigation_actions_tasks(
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc), datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAuditMitigationActionsTasksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAuditMitigationActionsTasksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>start_time</code> | <code>RFC3339DateTime</code> | Specify this filter to limit results to tasks that began on or after a specific date and time. |
| <code>end_time</code> | <code>RFC3339DateTime</code> | Specify this filter to limit results to tasks that were completed or canceled on or before a specific date and time. |
| <code>audit_task_id</code> | <code>str \| None</code> | Specify this filter to limit results to tasks that were applied to results for a specific audit.<br>**Default**: <code>None</code> |
| <code>finding_id</code> | <code>str \| None</code> | Specify this filter to limit results to tasks that were applied to a specific audit finding.<br>**Default**: <code>None</code> |
| <code>task_status</code> | <code>[AuditMitigationActionsTaskStatusOrStr](amazon_iot_device_management/models/enums/audit_mitigation_actions_task_status.py) \| None</code> | Specify this filter to limit results to tasks that are in a specific state.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time. The default is 25.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListAuditMitigationActionsTasksResponse](amazon_iot_device_management/models/list_audit_mitigation_actions_tasks_response.py), [ListAuditMitigationActionsTasksErrorBody](amazon_iot_device_management/errors/list_audit_mitigation_actions_tasks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAuditMitigationActionsTasksResponse](amazon_iot_device_management/models/list_audit_mitigation_actions_tasks_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAuditMitigationActionsTasksErrorBody](amazon_iot_device_management/errors/list_audit_mitigation_actions_tasks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_audit_suppressions(body: AuditSuppressionsListRequest | AuditSuppressionsListRequestDict, *, max_results: str | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAuditSuppressionsResponse, ListAuditSuppressionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists your Device Defender audit listings.

Requires permission to access the ListAuditSuppressions action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.list_audit_suppressions(AuditSuppressionsListRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAuditSuppressionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAuditSuppressionsErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.list_audit_suppressions(AuditSuppressionsListRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAuditSuppressionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAuditSuppressionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AuditSuppressionsListRequest](amazon_iot_device_management/models/audit_suppressions_list_request.py) \| [AuditSuppressionsListRequestDict](amazon_iot_device_management/models/audit_suppressions_list_request.py)</code> | The request body. |
| <code>max_results</code> | <code>str \| None</code> | Pagination limit<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Pagination token<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListAuditSuppressionsResponse](amazon_iot_device_management/models/list_audit_suppressions_response.py), [ListAuditSuppressionsErrorBody](amazon_iot_device_management/errors/list_audit_suppressions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAuditSuppressionsResponse](amazon_iot_device_management/models/list_audit_suppressions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAuditSuppressionsErrorBody](amazon_iot_device_management/errors/list_audit_suppressions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_audit_tasks(start_time: RFC3339DateTime, end_time: RFC3339DateTime, *, task_type: AuditTaskTypeOrStr | None = None, task_status: AuditMitigationActionsTaskStatusOrStr | None = None, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAuditTasksResponse, ListAuditTasksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the Device Defender audits that have been performed during a given time period.

Requires permission to access the ListAuditTasks action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.list_audit_tasks(
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc), datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAuditTasksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAuditTasksErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.list_audit_tasks(
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc), datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAuditTasksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAuditTasksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>start_time</code> | <code>RFC3339DateTime</code> | The beginning of the time period. Audit information is retained for a limited time (90 days). Requesting a start time prior to what is retained results in an "InvalidRequestException". |
| <code>end_time</code> | <code>RFC3339DateTime</code> | The end of the time period. |
| <code>task_type</code> | <code>[AuditTaskTypeOrStr](amazon_iot_device_management/models/enums/audit_task_type.py) \| None</code> | A filter to limit the output to the specified type of audit: can be one of "ON_DEMAND_AUDIT_TASK" or "SCHEDULED__AUDIT_TASK".<br>**Default**: <code>None</code> |
| <code>task_status</code> | <code>[AuditMitigationActionsTaskStatusOrStr](amazon_iot_device_management/models/enums/audit_mitigation_actions_task_status.py) \| None</code> | A filter to limit the output to audits with the specified completion status: can be one of "IN_PROGRESS", "COMPLETED", "FAILED", or "CANCELED".<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time. The default is 25.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListAuditTasksResponse](amazon_iot_device_management/models/list_audit_tasks_response.py), [ListAuditTasksErrorBody](amazon_iot_device_management/errors/list_audit_tasks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAuditTasksResponse](amazon_iot_device_management/models/list_audit_tasks_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAuditTasksErrorBody](amazon_iot_device_management/errors/list_audit_tasks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_related_resources_for_audit_finding(finding_id: str, *, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListRelatedResourcesForAuditFindingResponse, ListRelatedResourcesForAuditFindingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The related resources of an Audit finding. The following resources can be returned from calling this API:

DEVICE_CERTIFICATE

CA_CERTIFICATE

IOT_POLICY

COGNITO_IDENTITY_POOL

CLIENT_ID

ACCOUNT_SETTINGS

ROLE_ALIAS

IAM_ROLE

ISSUER_CERTIFICATE

This API is similar to DescribeAuditFinding's RelatedResources but provides pagination and is not limited to 10 resources. When calling DescribeAuditFinding for the intermediate CA revoked for active device certificates check, RelatedResources will not be populated. You must use this API, ListRelatedResourcesForAuditFinding, to list the certificates.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.list_related_resources_for_audit_finding("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRelatedResourcesForAuditFindingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRelatedResourcesForAuditFindingErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.list_related_resources_for_audit_finding("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRelatedResourcesForAuditFindingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRelatedResourcesForAuditFindingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>finding_id</code> | <code>str</code> | The finding Id. |
| <code>next_token</code> | <code>str \| None</code> | A token that can be used to retrieve the next set of results, or <code>null</code> if there are no additional results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListRelatedResourcesForAuditFindingResponse](amazon_iot_device_management/models/list_related_resources_for_audit_finding_response.py), [ListRelatedResourcesForAuditFindingErrorBody](amazon_iot_device_management/errors/list_related_resources_for_audit_finding_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListRelatedResourcesForAuditFindingResponse](amazon_iot_device_management/models/list_related_resources_for_audit_finding_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListRelatedResourcesForAuditFindingErrorBody](amazon_iot_device_management/errors/list_related_resources_for_audit_finding_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_scheduled_audits(*, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListScheduledAuditsResponse, ListScheduledAuditsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all of your scheduled audits.

Requires permission to access the ListScheduledAudits action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.list_scheduled_audits()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListScheduledAuditsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListScheduledAuditsErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.list_scheduled_audits()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListScheduledAuditsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListScheduledAuditsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time. The default is 25.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListScheduledAuditsResponse](amazon_iot_device_management/models/list_scheduled_audits_response.py), [ListScheduledAuditsErrorBody](amazon_iot_device_management/errors/list_scheduled_audits_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListScheduledAuditsResponse](amazon_iot_device_management/models/list_scheduled_audits_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListScheduledAuditsErrorBody](amazon_iot_device_management/errors/list_scheduled_audits_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_audit_mitigation_actions_task(task_id: str, body: AuditMitigationactionsTasksRequest | AuditMitigationactionsTasksRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartAuditMitigationActionsTaskResponse, StartAuditMitigationActionsTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a task that applies a set of mitigation actions to the specified target.

Requires permission to access the StartAuditMitigationActionsTask action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.start_audit_mitigation_actions_task(
    "some example string",
    AuditMitigationactionsTasksRequest(
        target=AuditMitigationActionsTaskTarget(),
        audit_check_to_actions_mapping={"key": {}},
        client_request_token="some example string",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartAuditMitigationActionsTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartAuditMitigationActionsTaskErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.start_audit_mitigation_actions_task(
    "some example string",
    AuditMitigationactionsTasksRequest(
        target=AuditMitigationActionsTaskTarget(),
        audit_check_to_actions_mapping={"key": {}},
        client_request_token="some example string",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartAuditMitigationActionsTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartAuditMitigationActionsTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>str</code> | A unique identifier for the task. You can use this identifier to check the status of the task or to cancel it. |
| <code>body</code> | <code>[AuditMitigationactionsTasksRequest](amazon_iot_device_management/models/audit_mitigationactions_tasks_request.py) \| [AuditMitigationactionsTasksRequestDict](amazon_iot_device_management/models/audit_mitigationactions_tasks_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[StartAuditMitigationActionsTaskResponse](amazon_iot_device_management/models/start_audit_mitigation_actions_task_response.py), [StartAuditMitigationActionsTaskErrorBody](amazon_iot_device_management/errors/start_audit_mitigation_actions_task_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartAuditMitigationActionsTaskResponse](amazon_iot_device_management/models/start_audit_mitigation_actions_task_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartAuditMitigationActionsTaskErrorBody](amazon_iot_device_management/errors/start_audit_mitigation_actions_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_on_demand_audit_task(body: AuditTasksRequest | AuditTasksRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartOnDemandAuditTaskResponse, StartOnDemandAuditTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an on-demand Device Defender audit.

Requires permission to access the StartOnDemandAuditTask action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.start_on_demand_audit_task(
    AuditTasksRequest(target_check_names=["some example string"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartOnDemandAuditTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartOnDemandAuditTaskErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.start_on_demand_audit_task(
    AuditTasksRequest(target_check_names=["some example string"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartOnDemandAuditTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartOnDemandAuditTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AuditTasksRequest](amazon_iot_device_management/models/audit_tasks_request.py) \| [AuditTasksRequestDict](amazon_iot_device_management/models/audit_tasks_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[StartOnDemandAuditTaskResponse](amazon_iot_device_management/models/start_on_demand_audit_task_response.py), [StartOnDemandAuditTaskErrorBody](amazon_iot_device_management/errors/start_on_demand_audit_task_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartOnDemandAuditTaskResponse](amazon_iot_device_management/models/start_on_demand_audit_task_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartOnDemandAuditTaskErrorBody](amazon_iot_device_management/errors/start_on_demand_audit_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_account_audit_configuration(body: AuditConfigurationRequest | AuditConfigurationRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateAccountAuditConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Configures or reconfigures the Device Defender audit settings for this account. Settings include how audit notifications are sent and which audit checks are enabled or disabled.

Requires permission to access the UpdateAccountAuditConfiguration action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.update_account_audit_configuration(AuditConfigurationRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAccountAuditConfigurationErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.update_account_audit_configuration(AuditConfigurationRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAccountAuditConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AuditConfigurationRequest](amazon_iot_device_management/models/audit_configuration_request.py) \| [AuditConfigurationRequestDict](amazon_iot_device_management/models/audit_configuration_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateAccountAuditConfigurationErrorBody](amazon_iot_device_management/errors/update_account_audit_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateAccountAuditConfigurationErrorBody](amazon_iot_device_management/errors/update_account_audit_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_audit_suppression(body: AuditSuppressionsUpdateRequest | AuditSuppressionsUpdateRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateAuditSuppressionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a Device Defender audit suppression.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.update_audit_suppression(
    AuditSuppressionsUpdateRequest(check_name="some example string", resource_identifier=ResourceIdentifier())
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAuditSuppressionErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.update_audit_suppression(
    AuditSuppressionsUpdateRequest(check_name="some example string", resource_identifier=ResourceIdentifier())
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAuditSuppressionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AuditSuppressionsUpdateRequest](amazon_iot_device_management/models/audit_suppressions_update_request.py) \| [AuditSuppressionsUpdateRequestDict](amazon_iot_device_management/models/audit_suppressions_update_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateAuditSuppressionErrorBody](amazon_iot_device_management/errors/update_audit_suppression_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateAuditSuppressionErrorBody](amazon_iot_device_management/errors/update_audit_suppression_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_scheduled_audit(scheduled_audit_name: str, body: AuditScheduledauditsRequestUpdateScheduledAudit | AuditScheduledauditsRequestUpdateScheduledAuditDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateScheduledAuditResponse, UpdateScheduledAuditErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a scheduled audit, including which checks are performed and how often the audit takes place.

Requires permission to access the UpdateScheduledAudit action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit.with_raw_response.update_scheduled_audit(
    "some example string", AuditScheduledauditsRequestUpdateScheduledAudit()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateScheduledAuditResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateScheduledAuditErrorBody
```

**Async**

```python
result = await async_client.audit.with_raw_response.update_scheduled_audit(
    "some example string", AuditScheduledauditsRequestUpdateScheduledAudit()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateScheduledAuditResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateScheduledAuditErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>scheduled_audit_name</code> | <code>str</code> | The name of the scheduled audit. (Max. 128 chars) |
| <code>body</code> | <code>[AuditScheduledauditsRequestUpdateScheduledAudit](amazon_iot_device_management/models/audit_scheduledaudits_request_update_scheduled_audit.py) \| [AuditScheduledauditsRequestUpdateScheduledAuditDict](amazon_iot_device_management/models/audit_scheduledaudits_request_update_scheduled_audit.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[UpdateScheduledAuditResponse](amazon_iot_device_management/models/update_scheduled_audit_response.py), [UpdateScheduledAuditErrorBody](amazon_iot_device_management/errors/update_scheduled_audit_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateScheduledAuditResponse](amazon_iot_device_management/models/update_scheduled_audit_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateScheduledAuditErrorBody](amazon_iot_device_management/errors/update_scheduled_audit_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Authorizer

> Source: [Authorizer](amazon_iot_device_management/apis/authorizer.py)

<details>
<summary><code>def create_authorizer(authorizer_name: str, body: AuthorizerRequest | AuthorizerRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateAuthorizerResponse, CreateAuthorizerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an authorizer.

Requires permission to access the CreateAuthorizer action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.authorizer.with_raw_response.create_authorizer(
    "some example string", AuthorizerRequest(authorizer_function_arn="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAuthorizerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAuthorizerErrorBody
```

**Async**

```python
result = await async_client.authorizer.with_raw_response.create_authorizer(
    "some example string", AuthorizerRequest(authorizer_function_arn="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAuthorizerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAuthorizerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>authorizer_name</code> | <code>str</code> | The authorizer name. |
| <code>body</code> | <code>[AuthorizerRequest](amazon_iot_device_management/models/authorizer_request.py) \| [AuthorizerRequestDict](amazon_iot_device_management/models/authorizer_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateAuthorizerResponse](amazon_iot_device_management/models/create_authorizer_response.py), [CreateAuthorizerErrorBody](amazon_iot_device_management/errors/create_authorizer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateAuthorizerResponse](amazon_iot_device_management/models/create_authorizer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateAuthorizerErrorBody](amazon_iot_device_management/errors/create_authorizer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_authorizer(authorizer_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteAuthorizerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an authorizer.

Requires permission to access the DeleteAuthorizer action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.authorizer.with_raw_response.delete_authorizer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAuthorizerErrorBody
```

**Async**

```python
result = await async_client.authorizer.with_raw_response.delete_authorizer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAuthorizerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>authorizer_name</code> | <code>str</code> | The name of the authorizer to delete. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteAuthorizerErrorBody](amazon_iot_device_management/errors/delete_authorizer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAuthorizerErrorBody](amazon_iot_device_management/errors/delete_authorizer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_authorizer(authorizer_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeAuthorizerResponse, DescribeAuthorizerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes an authorizer.

Requires permission to access the DescribeAuthorizer action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.authorizer.with_raw_response.describe_authorizer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeAuthorizerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAuthorizerErrorBody
```

**Async**

```python
result = await async_client.authorizer.with_raw_response.describe_authorizer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeAuthorizerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAuthorizerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>authorizer_name</code> | <code>str</code> | The name of the authorizer to describe. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeAuthorizerResponse](amazon_iot_device_management/models/describe_authorizer_response.py), [DescribeAuthorizerErrorBody](amazon_iot_device_management/errors/describe_authorizer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeAuthorizerResponse](amazon_iot_device_management/models/describe_authorizer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeAuthorizerErrorBody](amazon_iot_device_management/errors/describe_authorizer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def test_invoke_authorizer(authorizer_name: str, body: AuthorizerTestRequest | AuthorizerTestRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TestInvokeAuthorizerResponse, TestInvokeAuthorizerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tests a custom authorization behavior by invoking a specified custom authorizer. Use this to test and debug the custom authorization behavior of devices that connect to the IoT device gateway.

Requires permission to access the TestInvokeAuthorizer action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.authorizer.with_raw_response.test_invoke_authorizer("some example string", AuthorizerTestRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TestInvokeAuthorizerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestInvokeAuthorizerErrorBody
```

**Async**

```python
result = await async_client.authorizer.with_raw_response.test_invoke_authorizer(
    "some example string", AuthorizerTestRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TestInvokeAuthorizerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestInvokeAuthorizerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>authorizer_name</code> | <code>str</code> | The custom authorizer name. |
| <code>body</code> | <code>[AuthorizerTestRequest](amazon_iot_device_management/models/authorizer_test_request.py) \| [AuthorizerTestRequestDict](amazon_iot_device_management/models/authorizer_test_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[TestInvokeAuthorizerResponse](amazon_iot_device_management/models/test_invoke_authorizer_response.py), [TestInvokeAuthorizerErrorBody](amazon_iot_device_management/errors/test_invoke_authorizer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TestInvokeAuthorizerResponse](amazon_iot_device_management/models/test_invoke_authorizer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[TestInvokeAuthorizerErrorBody](amazon_iot_device_management/errors/test_invoke_authorizer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_authorizer(authorizer_name: str, body: AuthorizerRequestUpdateAuthorizer | AuthorizerRequestUpdateAuthorizerDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateAuthorizerResponse, UpdateAuthorizerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an authorizer.

Requires permission to access the UpdateAuthorizer action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.authorizer.with_raw_response.update_authorizer(
    "some example string", AuthorizerRequestUpdateAuthorizer()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAuthorizerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAuthorizerErrorBody
```

**Async**

```python
result = await async_client.authorizer.with_raw_response.update_authorizer(
    "some example string", AuthorizerRequestUpdateAuthorizer()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAuthorizerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAuthorizerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>authorizer_name</code> | <code>str</code> | The authorizer name. |
| <code>body</code> | <code>[AuthorizerRequestUpdateAuthorizer](amazon_iot_device_management/models/authorizer_request_update_authorizer.py) \| [AuthorizerRequestUpdateAuthorizerDict](amazon_iot_device_management/models/authorizer_request_update_authorizer.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[UpdateAuthorizerResponse](amazon_iot_device_management/models/update_authorizer_response.py), [UpdateAuthorizerErrorBody](amazon_iot_device_management/errors/update_authorizer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateAuthorizerResponse](amazon_iot_device_management/models/update_authorizer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateAuthorizerErrorBody](amazon_iot_device_management/errors/update_authorizer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Authorizers

> Source: [Authorizers](amazon_iot_device_management/apis/authorizers.py)

<details>
<summary><code>def list_authorizers(*, page_size: int | None = None, marker: str | None = None, is_ascending_order: bool | None = None, status: StatusAwsIoTAuthorizersApiOrStr | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAuthorizersResponse, ListAuthorizersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the authorizers registered in your account.

Requires permission to access the ListAuthorizers action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.authorizers.with_raw_response.list_authorizers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAuthorizersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAuthorizersErrorBody
```

**Async**

```python
result = await async_client.authorizers.with_raw_response.list_authorizers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAuthorizersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAuthorizersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page_size</code> | <code>int \| None</code> | The maximum number of results to return at one time.<br>**Default**: <code>None</code> |
| <code>marker</code> | <code>str \| None</code> | A marker used to get the next set of results.<br>**Default**: <code>None</code> |
| <code>is_ascending_order</code> | <code>bool \| None</code> | Return the list of authorizers in ascending alphabetical order.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusAwsIoTAuthorizersApiOrStr](amazon_iot_device_management/models/enums/status_aws_io_t_authorizers_api.py) \| None</code> | The status of the list authorizers request.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListAuthorizersResponse](amazon_iot_device_management/models/list_authorizers_response.py), [ListAuthorizersErrorBody](amazon_iot_device_management/errors/list_authorizers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAuthorizersResponse](amazon_iot_device_management/models/list_authorizers_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAuthorizersErrorBody](amazon_iot_device_management/errors/list_authorizers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## BehaviorModelTraining

> Source: [BehaviorModelTraining](amazon_iot_device_management/apis/behavior_model_training.py)

<details>
<summary><code>def get_behavior_model_training_summaries(*, security_profile_name: str | None = None, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetBehaviorModelTrainingSummariesResponse, GetBehaviorModelTrainingSummariesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a Device Defender's ML Detect Security Profile training model's status.

Requires permission to access the GetBehaviorModelTrainingSummaries action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.behavior_model_training.with_raw_response.get_behavior_model_training_summaries()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetBehaviorModelTrainingSummariesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBehaviorModelTrainingSummariesErrorBody
```

**Async**

```python
result = await async_client.behavior_model_training.with_raw_response.get_behavior_model_training_summaries()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetBehaviorModelTrainingSummariesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBehaviorModelTrainingSummariesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>security_profile_name</code> | <code>str \| None</code> | The name of the security profile.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time. The default is 10.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[GetBehaviorModelTrainingSummariesResponse](amazon_iot_device_management/models/get_behavior_model_training_summaries_response.py), [GetBehaviorModelTrainingSummariesErrorBody](amazon_iot_device_management/errors/get_behavior_model_training_summaries_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetBehaviorModelTrainingSummariesResponse](amazon_iot_device_management/models/get_behavior_model_training_summaries_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetBehaviorModelTrainingSummariesErrorBody](amazon_iot_device_management/errors/get_behavior_model_training_summaries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## BillingGroups

> Source: [BillingGroups](amazon_iot_device_management/apis/billing_groups.py)

<details>
<summary><code>def add_thing_to_billing_group(body: BillingGroupsAddThingToBillingGroupRequest | BillingGroupsAddThingToBillingGroupRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], AddThingToBillingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a thing to a billing group.

Requires permission to access the AddThingToBillingGroup action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.billing_groups.with_raw_response.add_thing_to_billing_group(
    BillingGroupsAddThingToBillingGroupRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddThingToBillingGroupErrorBody
```

**Async**

```python
result = await async_client.billing_groups.with_raw_response.add_thing_to_billing_group(
    BillingGroupsAddThingToBillingGroupRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddThingToBillingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BillingGroupsAddThingToBillingGroupRequest](amazon_iot_device_management/models/billing_groups_add_thing_to_billing_group_request.py) \| [BillingGroupsAddThingToBillingGroupRequestDict](amazon_iot_device_management/models/billing_groups_add_thing_to_billing_group_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [AddThingToBillingGroupErrorBody](amazon_iot_device_management/errors/add_thing_to_billing_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[AddThingToBillingGroupErrorBody](amazon_iot_device_management/errors/add_thing_to_billing_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_billing_group(billing_group_name: str, body: BillingGroupsRequest | BillingGroupsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateBillingGroupResponse, CreateBillingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a billing group.

Requires permission to access the CreateBillingGroup action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.billing_groups.with_raw_response.create_billing_group("some example string", BillingGroupsRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateBillingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBillingGroupErrorBody
```

**Async**

```python
result = await async_client.billing_groups.with_raw_response.create_billing_group(
    "some example string", BillingGroupsRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateBillingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBillingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>billing_group_name</code> | <code>str</code> | The name you wish to give to the billing group. |
| <code>body</code> | <code>[BillingGroupsRequest](amazon_iot_device_management/models/billing_groups_request.py) \| [BillingGroupsRequestDict](amazon_iot_device_management/models/billing_groups_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateBillingGroupResponse](amazon_iot_device_management/models/create_billing_group_response.py), [CreateBillingGroupErrorBody](amazon_iot_device_management/errors/create_billing_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateBillingGroupResponse](amazon_iot_device_management/models/create_billing_group_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateBillingGroupErrorBody](amazon_iot_device_management/errors/create_billing_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_billing_group(billing_group_name: str, *, expected_version: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteBillingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the billing group.

Requires permission to access the DeleteBillingGroup action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.billing_groups.with_raw_response.delete_billing_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBillingGroupErrorBody
```

**Async**

```python
result = await async_client.billing_groups.with_raw_response.delete_billing_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBillingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>billing_group_name</code> | <code>str</code> | The name of the billing group. |
| <code>expected_version</code> | <code>int \| None</code> | The expected version of the billing group. If the version of the billing group does not match the expected version specified in the request, the <code>DeleteBillingGroup</code> request is rejected with a <code>VersionConflictException</code>.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteBillingGroupErrorBody](amazon_iot_device_management/errors/delete_billing_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteBillingGroupErrorBody](amazon_iot_device_management/errors/delete_billing_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_billing_group(billing_group_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeBillingGroupResponse, DescribeBillingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a billing group.

Requires permission to access the DescribeBillingGroup action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.billing_groups.with_raw_response.describe_billing_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeBillingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBillingGroupErrorBody
```

**Async**

```python
result = await async_client.billing_groups.with_raw_response.describe_billing_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeBillingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBillingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>billing_group_name</code> | <code>str</code> | The name of the billing group. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeBillingGroupResponse](amazon_iot_device_management/models/describe_billing_group_response.py), [DescribeBillingGroupErrorBody](amazon_iot_device_management/errors/describe_billing_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeBillingGroupResponse](amazon_iot_device_management/models/describe_billing_group_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeBillingGroupErrorBody](amazon_iot_device_management/errors/describe_billing_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_billing_groups(*, next_token: str | None = None, max_results: int | None = None, name_prefix_filter: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListBillingGroupsResponse, ListBillingGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the billing groups you have created.

Requires permission to access the ListBillingGroups action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.billing_groups.with_raw_response.list_billing_groups()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBillingGroupsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillingGroupsErrorBody
```

**Async**

```python
result = await async_client.billing_groups.with_raw_response.list_billing_groups()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBillingGroupsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillingGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | To retrieve the next set of results, the <code>nextToken</code> value from a previous response; otherwise <b>null</b> to receive the first set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return per request.<br>**Default**: <code>None</code> |
| <code>name_prefix_filter</code> | <code>str \| None</code> | Limit the results to billing groups whose names have the given prefix.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListBillingGroupsResponse](amazon_iot_device_management/models/list_billing_groups_response.py), [ListBillingGroupsErrorBody](amazon_iot_device_management/errors/list_billing_groups_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListBillingGroupsResponse](amazon_iot_device_management/models/list_billing_groups_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListBillingGroupsErrorBody](amazon_iot_device_management/errors/list_billing_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_things_in_billing_group(billing_group_name: str, *, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListThingsInBillingGroupResponse, ListThingsInBillingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the things you have added to the given billing group.

Requires permission to access the ListThingsInBillingGroup action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.billing_groups.with_raw_response.list_things_in_billing_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThingsInBillingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThingsInBillingGroupErrorBody
```

**Async**

```python
result = await async_client.billing_groups.with_raw_response.list_things_in_billing_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThingsInBillingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThingsInBillingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>billing_group_name</code> | <code>str</code> | The name of the billing group. |
| <code>next_token</code> | <code>str \| None</code> | To retrieve the next set of results, the <code>nextToken</code> value from a previous response; otherwise <b>null</b> to receive the first set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return per request.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListThingsInBillingGroupResponse](amazon_iot_device_management/models/list_things_in_billing_group_response.py), [ListThingsInBillingGroupErrorBody](amazon_iot_device_management/errors/list_things_in_billing_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListThingsInBillingGroupResponse](amazon_iot_device_management/models/list_things_in_billing_group_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListThingsInBillingGroupErrorBody](amazon_iot_device_management/errors/list_things_in_billing_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_thing_from_billing_group(body: BillingGroupsRemoveThingFromBillingGroupRequest | BillingGroupsRemoveThingFromBillingGroupRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RemoveThingFromBillingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the given thing from the billing group.

Requires permission to access the RemoveThingFromBillingGroup action.

This call is asynchronous. It might take several seconds for the detachment to propagate.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.billing_groups.with_raw_response.remove_thing_from_billing_group(
    BillingGroupsRemoveThingFromBillingGroupRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveThingFromBillingGroupErrorBody
```

**Async**

```python
result = await async_client.billing_groups.with_raw_response.remove_thing_from_billing_group(
    BillingGroupsRemoveThingFromBillingGroupRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveThingFromBillingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BillingGroupsRemoveThingFromBillingGroupRequest](amazon_iot_device_management/models/billing_groups_remove_thing_from_billing_group_request.py) \| [BillingGroupsRemoveThingFromBillingGroupRequestDict](amazon_iot_device_management/models/billing_groups_remove_thing_from_billing_group_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [RemoveThingFromBillingGroupErrorBody](amazon_iot_device_management/errors/remove_thing_from_billing_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[RemoveThingFromBillingGroupErrorBody](amazon_iot_device_management/errors/remove_thing_from_billing_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_billing_group(billing_group_name: str, body: BillingGroupsRequestUpdateBillingGroup | BillingGroupsRequestUpdateBillingGroupDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateBillingGroupResponse, UpdateBillingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates information about the billing group.

Requires permission to access the UpdateBillingGroup action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.billing_groups.with_raw_response.update_billing_group(
    "some example string", BillingGroupsRequestUpdateBillingGroup(billing_group_properties=BillingGroupProperties())
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateBillingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBillingGroupErrorBody
```

**Async**

```python
result = await async_client.billing_groups.with_raw_response.update_billing_group(
    "some example string", BillingGroupsRequestUpdateBillingGroup(billing_group_properties=BillingGroupProperties())
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateBillingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBillingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>billing_group_name</code> | <code>str</code> | The name of the billing group. |
| <code>body</code> | <code>[BillingGroupsRequestUpdateBillingGroup](amazon_iot_device_management/models/billing_groups_request_update_billing_group.py) \| [BillingGroupsRequestUpdateBillingGroupDict](amazon_iot_device_management/models/billing_groups_request_update_billing_group.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[UpdateBillingGroupResponse](amazon_iot_device_management/models/update_billing_group_response.py), [UpdateBillingGroupErrorBody](amazon_iot_device_management/errors/update_billing_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateBillingGroupResponse](amazon_iot_device_management/models/update_billing_group_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateBillingGroupErrorBody](amazon_iot_device_management/errors/update_billing_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CacertificateApi

> Source: [CacertificateApi](amazon_iot_device_management/apis/cacertificate_api.py)

<details>
<summary><code>def delete_ca_certificate(ca_certificate_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteCaCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a registered CA certificate.

Requires permission to access the DeleteCACertificate action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cacertificate_api.with_raw_response.delete_ca_certificate("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCaCertificateErrorBody
```

**Async**

```python
result = await async_client.cacertificate_api.with_raw_response.delete_ca_certificate("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCaCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ca_certificate_id</code> | <code>str</code> | The ID of the certificate to delete. (The last part of the certificate ARN contains the certificate ID.) |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteCaCertificateErrorBody](amazon_iot_device_management/errors/delete_ca_certificate_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteCaCertificateErrorBody](amazon_iot_device_management/errors/delete_ca_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_ca_certificate(ca_certificate_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeCaCertificateResponse, DescribeCaCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a registered CA certificate.

Requires permission to access the DescribeCACertificate action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cacertificate_api.with_raw_response.describe_ca_certificate("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeCaCertificateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCaCertificateErrorBody
```

**Async**

```python
result = await async_client.cacertificate_api.with_raw_response.describe_ca_certificate("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeCaCertificateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCaCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ca_certificate_id</code> | <code>str</code> | The CA certificate identifier. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeCaCertificateResponse](amazon_iot_device_management/models/describe_ca_certificate_response.py), [DescribeCaCertificateErrorBody](amazon_iot_device_management/errors/describe_ca_certificate_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeCaCertificateResponse](amazon_iot_device_management/models/describe_ca_certificate_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeCaCertificateErrorBody](amazon_iot_device_management/errors/describe_ca_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_ca_certificate(body: CacertificateRequestRegisterCaCertificate | CacertificateRequestRegisterCaCertificateDict, *, set_as_active: bool | None = None, allow_auto_registration: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RegisterCaCertificateResponse, RegisterCaCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers a CA certificate with Amazon Web Services IoT Core. There is no limit to the number of CA certificates you can register in your Amazon Web Services account. You can register up to 10 CA certificates with the same CA subject field per Amazon Web Services account.

Requires permission to access the RegisterCACertificate action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cacertificate_api.with_raw_response.register_ca_certificate(
    CacertificateRequestRegisterCaCertificate(ca_certificate="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RegisterCaCertificateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterCaCertificateErrorBody
```

**Async**

```python
result = await async_client.cacertificate_api.with_raw_response.register_ca_certificate(
    CacertificateRequestRegisterCaCertificate(ca_certificate="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RegisterCaCertificateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterCaCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CacertificateRequestRegisterCaCertificate](amazon_iot_device_management/models/cacertificate_request_register_ca_certificate.py) \| [CacertificateRequestRegisterCaCertificateDict](amazon_iot_device_management/models/cacertificate_request_register_ca_certificate.py)</code> | The request body. |
| <code>set_as_active</code> | <code>bool \| None</code> | <p>A boolean value that specifies if the CA certificate is set to active.</p> <p>Valid values: <code>ACTIVE \| INACTIVE</code> </p><br>**Default**: <code>None</code> |
| <code>allow_auto_registration</code> | <code>bool \| None</code> | Allows this CA certificate to be used for auto registration of device certificates.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[RegisterCaCertificateResponse](amazon_iot_device_management/models/register_ca_certificate_response.py), [RegisterCaCertificateErrorBody](amazon_iot_device_management/errors/register_ca_certificate_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RegisterCaCertificateResponse](amazon_iot_device_management/models/register_ca_certificate_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RegisterCaCertificateErrorBody](amazon_iot_device_management/errors/register_ca_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486, 487, 488, 489 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_ca_certificate(ca_certificate_id: str, body: CacertificateRequest | CacertificateRequestDict, *, new_status: CaCertificateStatusOrStr | None = None, new_auto_registration_status: AutoRegistrationStatusOrStr | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateCaCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a registered CA certificate.

Requires permission to access the UpdateCACertificate action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cacertificate_api.with_raw_response.update_ca_certificate("some example string", CacertificateRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCaCertificateErrorBody
```

**Async**

```python
result = await async_client.cacertificate_api.with_raw_response.update_ca_certificate(
    "some example string", CacertificateRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCaCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ca_certificate_id</code> | <code>str</code> | The CA certificate identifier. |
| <code>body</code> | <code>[CacertificateRequest](amazon_iot_device_management/models/cacertificate_request.py) \| [CacertificateRequestDict](amazon_iot_device_management/models/cacertificate_request.py)</code> | The request body. |
| <code>new_status</code> | <code>[CaCertificateStatusOrStr](amazon_iot_device_management/models/enums/ca_certificate_status.py) \| None</code> | <p>The updated status of the CA certificate.</p> <p> <b>Note:</b> The status value REGISTER_INACTIVE is deprecated and should not be used.</p><br>**Default**: <code>None</code> |
| <code>new_auto_registration_status</code> | <code>[AutoRegistrationStatusOrStr](amazon_iot_device_management/models/enums/auto_registration_status.py) \| None</code> | The new value for the auto registration status. Valid values are: "ENABLE" or "DISABLE".<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [UpdateCaCertificateErrorBody](amazon_iot_device_management/errors/update_ca_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateCaCertificateErrorBody](amazon_iot_device_management/errors/update_ca_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Cacertificates

> Source: [Cacertificates](amazon_iot_device_management/apis/cacertificates.py)

<details>
<summary><code>def list_ca_certificates(*, page_size: int | None = None, marker: str | None = None, is_ascending_order: bool | None = None, template_name: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCaCertificatesResponse, ListCaCertificatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the CA certificates registered for your Amazon Web Services account.

The results are paginated with a default page size of 25. You can use the returned marker to retrieve additional results.

Requires permission to access the ListCACertificates action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cacertificates.with_raw_response.list_ca_certificates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCaCertificatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCaCertificatesErrorBody
```

**Async**

```python
result = await async_client.cacertificates.with_raw_response.list_ca_certificates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCaCertificatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCaCertificatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page_size</code> | <code>int \| None</code> | The result page size.<br>**Default**: <code>None</code> |
| <code>marker</code> | <code>str \| None</code> | The marker for the next set of results.<br>**Default**: <code>None</code> |
| <code>is_ascending_order</code> | <code>bool \| None</code> | Determines the order of the results.<br>**Default**: <code>None</code> |
| <code>template_name</code> | <code>str \| None</code> | The name of the provisioning template.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListCaCertificatesResponse](amazon_iot_device_management/models/list_ca_certificates_response.py), [ListCaCertificatesErrorBody](amazon_iot_device_management/errors/list_ca_certificates_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCaCertificatesResponse](amazon_iot_device_management/models/list_ca_certificates_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCaCertificatesErrorBody](amazon_iot_device_management/errors/list_ca_certificates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CancelCertificateTransfer

> Source: [CancelCertificateTransfer](amazon_iot_device_management/apis/cancel_certificate_transfer.py)

<details>
<summary><code>def cancel_certificate_transfer(certificate_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CancelCertificateTransferErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a pending transfer for the specified certificate.

Note Only the transfer source account can use this operation to cancel a transfer. (Transfer destinations can use RejectCertificateTransfer instead.) After transfer, IoT returns the certificate to the source account in the INACTIVE state. After the destination account has accepted the transfer, the transfer cannot be cancelled.

After a certificate transfer is cancelled, the status of the certificate changes from PENDING_TRANSFER to INACTIVE.

Requires permission to access the CancelCertificateTransfer action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cancel_certificate_transfer.with_raw_response.cancel_certificate_transfer("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelCertificateTransferErrorBody
```

**Async**

```python
result = await async_client.cancel_certificate_transfer.with_raw_response.cancel_certificate_transfer(
    "some example string"
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelCertificateTransferErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>certificate_id</code> | <code>str</code> | The ID of the certificate. (The last part of the certificate ARN contains the certificate ID.) |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [CancelCertificateTransferErrorBody](amazon_iot_device_management/errors/cancel_certificate_transfer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CancelCertificateTransferErrorBody](amazon_iot_device_management/errors/cancel_certificate_transfer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CertificateApi

> Source: [CertificateApi](amazon_iot_device_management/apis/certificate_api.py)

<details>
<summary><code>def register_certificate(body: CertificateRegisterRequest | CertificateRegisterRequestDict, *, set_as_active: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RegisterCertificateResponse, RegisterCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers a device certificate with IoT in the same certificate mode as the signing CA. If you have more than one CA certificate that has the same subject field, you must specify the CA certificate that was used to sign the device certificate being registered.

Requires permission to access the RegisterCertificate action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificate_api.with_raw_response.register_certificate(
    CertificateRegisterRequest(certificate_pem="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RegisterCertificateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterCertificateErrorBody
```

**Async**

```python
result = await async_client.certificate_api.with_raw_response.register_certificate(
    CertificateRegisterRequest(certificate_pem="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RegisterCertificateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CertificateRegisterRequest](amazon_iot_device_management/models/certificate_register_request.py) \| [CertificateRegisterRequestDict](amazon_iot_device_management/models/certificate_register_request.py)</code> | The request body. |
| <code>set_as_active</code> | <code>bool \| None</code> | <p>A boolean value that specifies if the certificate is set to active.</p> <p>Valid values: <code>ACTIVE \| INACTIVE</code> </p><br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[RegisterCertificateResponse](amazon_iot_device_management/models/register_certificate_response.py), [RegisterCertificateErrorBody](amazon_iot_device_management/errors/register_certificate_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RegisterCertificateResponse](amazon_iot_device_management/models/register_certificate_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RegisterCertificateErrorBody](amazon_iot_device_management/errors/register_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486, 487, 488 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_certificate_without_ca(body: CertificateRegisterNoCaRequest | CertificateRegisterNoCaRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RegisterCertificateWithoutCaResponse, RegisterCertificateWithoutCaErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Register a certificate that does not have a certificate authority (CA). For supported certificates, consult Certificate signing algorithms supported by IoT.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificate_api.with_raw_response.register_certificate_without_ca(
    CertificateRegisterNoCaRequest(certificate_pem="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RegisterCertificateWithoutCaResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterCertificateWithoutCaErrorBody
```

**Async**

```python
result = await async_client.certificate_api.with_raw_response.register_certificate_without_ca(
    CertificateRegisterNoCaRequest(certificate_pem="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RegisterCertificateWithoutCaResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterCertificateWithoutCaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CertificateRegisterNoCaRequest](amazon_iot_device_management/models/certificate_register_no_ca_request.py) \| [CertificateRegisterNoCaRequestDict](amazon_iot_device_management/models/certificate_register_no_ca_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[RegisterCertificateWithoutCaResponse](amazon_iot_device_management/models/register_certificate_without_ca_response.py), [RegisterCertificateWithoutCaErrorBody](amazon_iot_device_management/errors/register_certificate_without_ca_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RegisterCertificateWithoutCaResponse](amazon_iot_device_management/models/register_certificate_without_ca_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RegisterCertificateWithoutCaErrorBody](amazon_iot_device_management/errors/register_certificate_without_ca_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486, 487 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Certificates

> Source: [Certificates](amazon_iot_device_management/apis/certificates.py)

<details>
<summary><code>def create_certificate_from_csr(body: CertificatesRequest | CertificatesRequestDict, *, set_as_active: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateCertificateFromCsrResponse, CreateCertificateFromCsrErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an X.509 certificate using the specified certificate signing request.

Requires permission to access the CreateCertificateFromCsr action.

The CSR must include a public key that is either an RSA key with a length of at least 2048 bits or an ECC key from NIST P-25 or NIST P-384 curves. For supported certificates, consult Certificate signing algorithms supported by IoT.

Reusing the same certificate signing request (CSR) results in a distinct certificate.

You can create multiple certificates in a batch by creating a directory, copying multiple .csr files into that directory, and then specifying that directory on the command line. The following commands show how to create a batch of certificates given a batch of CSRs. In the following commands, we assume that a set of CSRs are located inside of the directory my-csr-directory:

On Linux and OS X, the command is:

$ ls my-csr-directory/ | xargs -I {} aws iot create-certificate-from-csr --certificate-signing-request file://my-csr-directory/{}

This command lists all of the CSRs in my-csr-directory and pipes each CSR file name to the aws iot create-certificate-from-csr Amazon Web Services CLI command to create a certificate for the corresponding CSR.

You can also run the aws iot create-certificate-from-csr part of the command in parallel to speed up the certificate creation process:

$ ls my-csr-directory/ | xargs -P 10 -I {} aws iot create-certificate-from-csr --certificate-signing-request file://my-csr-directory/{}

On Windows PowerShell, the command to create certificates for all CSRs in my-csr-directory is:

> ls -Name my-csr-directory | %{aws iot create-certificate-from-csr --certificate-signing-request file://my-csr-directory/$_}

On a Windows command prompt, the command to create certificates for all CSRs in my-csr-directory is:

> forfiles /p my-csr-directory /c "cmd /c aws iot create-certificate-from-csr --certificate-signing-request file://@path"

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificates.with_raw_response.create_certificate_from_csr(
    CertificatesRequest(certificate_signing_request="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCertificateFromCsrResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCertificateFromCsrErrorBody
```

**Async**

```python
result = await async_client.certificates.with_raw_response.create_certificate_from_csr(
    CertificatesRequest(certificate_signing_request="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCertificateFromCsrResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCertificateFromCsrErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CertificatesRequest](amazon_iot_device_management/models/certificates_request.py) \| [CertificatesRequestDict](amazon_iot_device_management/models/certificates_request.py)</code> | The request body. |
| <code>set_as_active</code> | <code>bool \| None</code> | Specifies whether the certificate is active.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateCertificateFromCsrResponse](amazon_iot_device_management/models/create_certificate_from_csr_response.py), [CreateCertificateFromCsrErrorBody](amazon_iot_device_management/errors/create_certificate_from_csr_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateCertificateFromCsrResponse](amazon_iot_device_management/models/create_certificate_from_csr_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateCertificateFromCsrErrorBody](amazon_iot_device_management/errors/create_certificate_from_csr_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_certificate(certificate_id: str, *, force_delete: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified certificate.

A certificate cannot be deleted if it has a policy or IoT thing attached to it or if its status is set to ACTIVE. To delete a certificate, first use the DetachPolicy action to detach all policies. Next, use the UpdateCertificate action to set the certificate to the INACTIVE status.

Requires permission to access the DeleteCertificate action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificates.with_raw_response.delete_certificate("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCertificateErrorBody
```

**Async**

```python
result = await async_client.certificates.with_raw_response.delete_certificate("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>certificate_id</code> | <code>str</code> | The ID of the certificate. (The last part of the certificate ARN contains the certificate ID.) |
| <code>force_delete</code> | <code>bool \| None</code> | Forces the deletion of a certificate if it is inactive and is not attached to an IoT thing.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [DeleteCertificateErrorBody](amazon_iot_device_management/errors/delete_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteCertificateErrorBody](amazon_iot_device_management/errors/delete_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486, 487 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_certificate(certificate_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeCertificateResponse, DescribeCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the specified certificate.

Requires permission to access the DescribeCertificate action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificates.with_raw_response.describe_certificate("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeCertificateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCertificateErrorBody
```

**Async**

```python
result = await async_client.certificates.with_raw_response.describe_certificate("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeCertificateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>certificate_id</code> | <code>str</code> | The ID of the certificate. (The last part of the certificate ARN contains the certificate ID.) |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeCertificateResponse](amazon_iot_device_management/models/describe_certificate_response.py), [DescribeCertificateErrorBody](amazon_iot_device_management/errors/describe_certificate_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeCertificateResponse](amazon_iot_device_management/models/describe_certificate_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeCertificateErrorBody](amazon_iot_device_management/errors/describe_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_certificates(*, page_size: int | None = None, marker: str | None = None, is_ascending_order: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCertificatesResponse, ListCertificatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the certificates registered in your Amazon Web Services account.

The results are paginated with a default page size of 25. You can use the returned marker to retrieve additional results.

Requires permission to access the ListCertificates action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificates.with_raw_response.list_certificates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCertificatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCertificatesErrorBody
```

**Async**

```python
result = await async_client.certificates.with_raw_response.list_certificates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCertificatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCertificatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page_size</code> | <code>int \| None</code> | The result page size.<br>**Default**: <code>None</code> |
| <code>marker</code> | <code>str \| None</code> | The marker for the next set of results.<br>**Default**: <code>None</code> |
| <code>is_ascending_order</code> | <code>bool \| None</code> | Specifies the order for results. If True, the results are returned in ascending order, based on the creation date.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListCertificatesResponse](amazon_iot_device_management/models/list_certificates_response.py), [ListCertificatesErrorBody](amazon_iot_device_management/errors/list_certificates_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCertificatesResponse](amazon_iot_device_management/models/list_certificates_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCertificatesErrorBody](amazon_iot_device_management/errors/list_certificates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_certificate(certificate_id: str, new_status: CertificateStatusOrStr, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the status of the specified certificate. This operation is idempotent.

Requires permission to access the UpdateCertificate action.

Certificates must be in the ACTIVE state to authenticate devices that use a certificate to connect to IoT.

Within a few minutes of updating a certificate from the ACTIVE state to any other state, IoT disconnects all devices that used that certificate to connect. Devices cannot use a certificate that is not in the ACTIVE state to reconnect.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificates.with_raw_response.update_certificate("some example string", CertificateStatus.ACTIVE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCertificateErrorBody
```

**Async**

```python
result = await async_client.certificates.with_raw_response.update_certificate(
    "some example string", CertificateStatus.ACTIVE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>certificate_id</code> | <code>str</code> | The ID of the certificate. (The last part of the certificate ARN contains the certificate ID.) |
| <code>new_status</code> | <code>[CertificateStatusOrStr](amazon_iot_device_management/models/enums/certificate_status.py)</code> | <p>The new status.</p> <p> <b>Note:</b> Setting the status to PENDING_TRANSFER or PENDING_ACTIVATION will result in an exception being thrown. PENDING_TRANSFER and PENDING_ACTIVATION are statuses used internally by IoT. They are not intended for developer use.</p> <p> <b>Note:</b> The status value REGISTER_INACTIVE is deprecated and should not be used.</p> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [UpdateCertificateErrorBody](amazon_iot_device_management/errors/update_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateCertificateErrorBody](amazon_iot_device_management/errors/update_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CertificatesByCa

> Source: [CertificatesByCa](amazon_iot_device_management/apis/certificates_by_ca.py)

<details>
<summary><code>def list_certificates_by_ca(ca_certificate_id: str, *, page_size: int | None = None, marker: str | None = None, is_ascending_order: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCertificatesByCaResponse, ListCertificatesByCaErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the device certificates signed by the specified CA certificate.

Requires permission to access the ListCertificatesByCA action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificates_by_ca.with_raw_response.list_certificates_by_ca("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCertificatesByCaResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCertificatesByCaErrorBody
```

**Async**

```python
result = await async_client.certificates_by_ca.with_raw_response.list_certificates_by_ca("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCertificatesByCaResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCertificatesByCaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ca_certificate_id</code> | <code>str</code> | The ID of the CA certificate. This operation will list all registered device certificate that were signed by this CA certificate. |
| <code>page_size</code> | <code>int \| None</code> | The result page size.<br>**Default**: <code>None</code> |
| <code>marker</code> | <code>str \| None</code> | The marker for the next set of results.<br>**Default**: <code>None</code> |
| <code>is_ascending_order</code> | <code>bool \| None</code> | Specifies the order for results. If True, the results are returned in ascending order, based on the creation date.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListCertificatesByCaResponse](amazon_iot_device_management/models/list_certificates_by_ca_response.py), [ListCertificatesByCaErrorBody](amazon_iot_device_management/errors/list_certificates_by_ca_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCertificatesByCaResponse](amazon_iot_device_management/models/list_certificates_by_ca_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCertificatesByCaErrorBody](amazon_iot_device_management/errors/list_certificates_by_ca_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CertificatesOutGoing

> Source: [CertificatesOutGoing](amazon_iot_device_management/apis/certificates_out_going.py)

<details>
<summary><code>def list_outgoing_certificates(*, page_size: int | None = None, marker: str | None = None, is_ascending_order: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListOutgoingCertificatesResponse, ListOutgoingCertificatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists certificates that are being transferred but not yet accepted.

Requires permission to access the ListOutgoingCertificates action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificates_out_going.with_raw_response.list_outgoing_certificates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListOutgoingCertificatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOutgoingCertificatesErrorBody
```

**Async**

```python
result = await async_client.certificates_out_going.with_raw_response.list_outgoing_certificates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListOutgoingCertificatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOutgoingCertificatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page_size</code> | <code>int \| None</code> | The result page size.<br>**Default**: <code>None</code> |
| <code>marker</code> | <code>str \| None</code> | The marker for the next set of results.<br>**Default**: <code>None</code> |
| <code>is_ascending_order</code> | <code>bool \| None</code> | Specifies the order for results. If True, the results are returned in ascending order, based on the creation date.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListOutgoingCertificatesResponse](amazon_iot_device_management/models/list_outgoing_certificates_response.py), [ListOutgoingCertificatesErrorBody](amazon_iot_device_management/errors/list_outgoing_certificates_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListOutgoingCertificatesResponse](amazon_iot_device_management/models/list_outgoing_certificates_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListOutgoingCertificatesErrorBody](amazon_iot_device_management/errors/list_outgoing_certificates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Confirmdestination

> Source: [Confirmdestination](amazon_iot_device_management/apis/confirmdestination.py)

<details>
<summary><code>def confirm_topic_rule_destination(confirmation_token: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], ConfirmTopicRuleDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Confirms a topic rule destination. When you create a rule requiring a destination, IoT sends a confirmation message to the endpoint or base address you specify. The message includes a token which you pass back when calling ConfirmTopicRuleDestination to confirm that you own or have access to the endpoint.

Requires permission to access the ConfirmTopicRuleDestination action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.confirmdestination.with_raw_response.confirm_topic_rule_destination("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmTopicRuleDestinationErrorBody
```

**Async**

```python
result = await async_client.confirmdestination.with_raw_response.confirm_topic_rule_destination("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmTopicRuleDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>confirmation_token</code> | <code>str</code> | The token used to confirm ownership or access to the topic rule confirmation URL. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [ConfirmTopicRuleDestinationErrorBody](amazon_iot_device_management/errors/confirm_topic_rule_destination_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[ConfirmTopicRuleDestinationErrorBody](amazon_iot_device_management/errors/confirm_topic_rule_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CustomMetric

> Source: [CustomMetric](amazon_iot_device_management/apis/custom_metric.py)

<details>
<summary><code>def create_custom_metric(metric_name: str, body: CustomMetricRequest | CustomMetricRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateCustomMetricResponse, CreateCustomMetricErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use this API to define a Custom Metric published by your devices to Device Defender.

Requires permission to access the CreateCustomMetric action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_metric.with_raw_response.create_custom_metric(
    "some example string",
    CustomMetricRequest(metric_type=MetricType.STRING_LIST, client_request_token="some example string"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCustomMetricResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCustomMetricErrorBody
```

**Async**

```python
result = await async_client.custom_metric.with_raw_response.create_custom_metric(
    "some example string",
    CustomMetricRequest(metric_type=MetricType.STRING_LIST, client_request_token="some example string"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCustomMetricResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCustomMetricErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>metric_name</code> | <code>str</code> | The name of the custom metric. This will be used in the metric report submitted from the device/thing. The name can't begin with <code>aws:</code>. You can't change the name after you define it. |
| <code>body</code> | <code>[CustomMetricRequest](amazon_iot_device_management/models/custom_metric_request.py) \| [CustomMetricRequestDict](amazon_iot_device_management/models/custom_metric_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateCustomMetricResponse](amazon_iot_device_management/models/create_custom_metric_response.py), [CreateCustomMetricErrorBody](amazon_iot_device_management/errors/create_custom_metric_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateCustomMetricResponse](amazon_iot_device_management/models/create_custom_metric_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateCustomMetricErrorBody](amazon_iot_device_management/errors/create_custom_metric_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_custom_metric(metric_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteCustomMetricErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Device Defender detect custom metric.

Requires permission to access the DeleteCustomMetric action.

Before you can delete a custom metric, you must first remove the custom metric from all security profiles it's a part of. The security profile associated with the custom metric can be found using the ListSecurityProfiles API with metricName set to your custom metric name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_metric.with_raw_response.delete_custom_metric("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCustomMetricErrorBody
```

**Async**

```python
result = await async_client.custom_metric.with_raw_response.delete_custom_metric("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCustomMetricErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>metric_name</code> | <code>str</code> | The name of the custom metric. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteCustomMetricErrorBody](amazon_iot_device_management/errors/delete_custom_metric_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteCustomMetricErrorBody](amazon_iot_device_management/errors/delete_custom_metric_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_custom_metric(metric_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeCustomMetricResponse, DescribeCustomMetricErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a Device Defender detect custom metric.

Requires permission to access the DescribeCustomMetric action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_metric.with_raw_response.describe_custom_metric("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeCustomMetricResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCustomMetricErrorBody
```

**Async**

```python
result = await async_client.custom_metric.with_raw_response.describe_custom_metric("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeCustomMetricResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCustomMetricErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>metric_name</code> | <code>str</code> | The name of the custom metric. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeCustomMetricResponse](amazon_iot_device_management/models/describe_custom_metric_response.py), [DescribeCustomMetricErrorBody](amazon_iot_device_management/errors/describe_custom_metric_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeCustomMetricResponse](amazon_iot_device_management/models/describe_custom_metric_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeCustomMetricErrorBody](amazon_iot_device_management/errors/describe_custom_metric_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_custom_metric(metric_name: str, body: CustomMetricRequestUpdateCustomMetric | CustomMetricRequestUpdateCustomMetricDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateCustomMetricResponse, UpdateCustomMetricErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a Device Defender detect custom metric.

Requires permission to access the UpdateCustomMetric action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_metric.with_raw_response.update_custom_metric(
    "some example string", CustomMetricRequestUpdateCustomMetric(display_name="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateCustomMetricResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCustomMetricErrorBody
```

**Async**

```python
result = await async_client.custom_metric.with_raw_response.update_custom_metric(
    "some example string", CustomMetricRequestUpdateCustomMetric(display_name="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateCustomMetricResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCustomMetricErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>metric_name</code> | <code>str</code> | The name of the custom metric. Cannot be updated. |
| <code>body</code> | <code>[CustomMetricRequestUpdateCustomMetric](amazon_iot_device_management/models/custom_metric_request_update_custom_metric.py) \| [CustomMetricRequestUpdateCustomMetricDict](amazon_iot_device_management/models/custom_metric_request_update_custom_metric.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[UpdateCustomMetricResponse](amazon_iot_device_management/models/update_custom_metric_response.py), [UpdateCustomMetricErrorBody](amazon_iot_device_management/errors/update_custom_metric_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateCustomMetricResponse](amazon_iot_device_management/models/update_custom_metric_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateCustomMetricErrorBody](amazon_iot_device_management/errors/update_custom_metric_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CustomMetrics

> Source: [CustomMetrics](amazon_iot_device_management/apis/custom_metrics.py)

<details>
<summary><code>def list_custom_metrics(*, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCustomMetricsResponse, ListCustomMetricsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists your Device Defender detect custom metrics.

Requires permission to access the ListCustomMetrics action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_metrics.with_raw_response.list_custom_metrics()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCustomMetricsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCustomMetricsErrorBody
```

**Async**

```python
result = await async_client.custom_metrics.with_raw_response.list_custom_metrics()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCustomMetricsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCustomMetricsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time. The default is 25.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListCustomMetricsResponse](amazon_iot_device_management/models/list_custom_metrics_response.py), [ListCustomMetricsErrorBody](amazon_iot_device_management/errors/list_custom_metrics_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCustomMetricsResponse](amazon_iot_device_management/models/list_custom_metrics_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCustomMetricsErrorBody](amazon_iot_device_management/errors/list_custom_metrics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DefaultAuthorizer

> Source: [DefaultAuthorizer](amazon_iot_device_management/apis/default_authorizer.py)

<details>
<summary><code>def clear_default_authorizer(*, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], ClearDefaultAuthorizerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Clears the default authorizer.

Requires permission to access the ClearDefaultAuthorizer action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.default_authorizer.with_raw_response.clear_default_authorizer()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ClearDefaultAuthorizerErrorBody
```

**Async**

```python
result = await async_client.default_authorizer.with_raw_response.clear_default_authorizer()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ClearDefaultAuthorizerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [ClearDefaultAuthorizerErrorBody](amazon_iot_device_management/errors/clear_default_authorizer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[ClearDefaultAuthorizerErrorBody](amazon_iot_device_management/errors/clear_default_authorizer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_default_authorizer(*, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDefaultAuthorizerResponse, DescribeDefaultAuthorizerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the default authorizer.

Requires permission to access the DescribeDefaultAuthorizer action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.default_authorizer.with_raw_response.describe_default_authorizer()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDefaultAuthorizerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDefaultAuthorizerErrorBody
```

**Async**

```python
result = await async_client.default_authorizer.with_raw_response.describe_default_authorizer()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDefaultAuthorizerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDefaultAuthorizerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeDefaultAuthorizerResponse](amazon_iot_device_management/models/describe_default_authorizer_response.py), [DescribeDefaultAuthorizerErrorBody](amazon_iot_device_management/errors/describe_default_authorizer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDefaultAuthorizerResponse](amazon_iot_device_management/models/describe_default_authorizer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeDefaultAuthorizerErrorBody](amazon_iot_device_management/errors/describe_default_authorizer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_default_authorizer(body: DefaultAuthorizerRequest | DefaultAuthorizerRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SetDefaultAuthorizerResponse, SetDefaultAuthorizerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the default authorizer. This will be used if a websocket connection is made without specifying an authorizer.

Requires permission to access the SetDefaultAuthorizer action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.default_authorizer.with_raw_response.set_default_authorizer(
    DefaultAuthorizerRequest(authorizer_name="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SetDefaultAuthorizerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetDefaultAuthorizerErrorBody
```

**Async**

```python
result = await async_client.default_authorizer.with_raw_response.set_default_authorizer(
    DefaultAuthorizerRequest(authorizer_name="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SetDefaultAuthorizerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetDefaultAuthorizerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DefaultAuthorizerRequest](amazon_iot_device_management/models/default_authorizer_request.py) \| [DefaultAuthorizerRequestDict](amazon_iot_device_management/models/default_authorizer_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[SetDefaultAuthorizerResponse](amazon_iot_device_management/models/set_default_authorizer_response.py), [SetDefaultAuthorizerErrorBody](amazon_iot_device_management/errors/set_default_authorizer_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SetDefaultAuthorizerResponse](amazon_iot_device_management/models/set_default_authorizer_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[SetDefaultAuthorizerErrorBody](amazon_iot_device_management/errors/set_default_authorizer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Destinations

> Source: [Destinations](amazon_iot_device_management/apis/destinations.py)

<details>
<summary><code>def create_topic_rule_destination(body: DestinationsRequest | DestinationsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateTopicRuleDestinationResponse, CreateTopicRuleDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a topic rule destination. The destination must be confirmed prior to use.

Requires permission to access the CreateTopicRuleDestination action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.destinations.with_raw_response.create_topic_rule_destination(
    DestinationsRequest(destination_configuration=DestinationConfiguration())
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateTopicRuleDestinationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTopicRuleDestinationErrorBody
```

**Async**

```python
result = await async_client.destinations.with_raw_response.create_topic_rule_destination(
    DestinationsRequest(destination_configuration=DestinationConfiguration())
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateTopicRuleDestinationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTopicRuleDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DestinationsRequest](amazon_iot_device_management/models/destinations_request.py) \| [DestinationsRequestDict](amazon_iot_device_management/models/destinations_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateTopicRuleDestinationResponse](amazon_iot_device_management/models/create_topic_rule_destination_response.py), [CreateTopicRuleDestinationErrorBody](amazon_iot_device_management/errors/create_topic_rule_destination_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateTopicRuleDestinationResponse](amazon_iot_device_management/models/create_topic_rule_destination_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateTopicRuleDestinationErrorBody](amazon_iot_device_management/errors/create_topic_rule_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_topic_rule_destination(arn: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteTopicRuleDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a topic rule destination.

Requires permission to access the DeleteTopicRuleDestination action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.destinations.with_raw_response.delete_topic_rule_destination("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTopicRuleDestinationErrorBody
```

**Async**

```python
result = await async_client.destinations.with_raw_response.delete_topic_rule_destination("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTopicRuleDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | The ARN of the topic rule destination to delete. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteTopicRuleDestinationErrorBody](amazon_iot_device_management/errors/delete_topic_rule_destination_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteTopicRuleDestinationErrorBody](amazon_iot_device_management/errors/delete_topic_rule_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_topic_rule_destination(arn: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetTopicRuleDestinationResponse, GetTopicRuleDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a topic rule destination.

Requires permission to access the GetTopicRuleDestination action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.destinations.with_raw_response.get_topic_rule_destination("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTopicRuleDestinationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTopicRuleDestinationErrorBody
```

**Async**

```python
result = await async_client.destinations.with_raw_response.get_topic_rule_destination("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTopicRuleDestinationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTopicRuleDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | The ARN of the topic rule destination. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[GetTopicRuleDestinationResponse](amazon_iot_device_management/models/get_topic_rule_destination_response.py), [GetTopicRuleDestinationErrorBody](amazon_iot_device_management/errors/get_topic_rule_destination_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetTopicRuleDestinationResponse](amazon_iot_device_management/models/get_topic_rule_destination_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetTopicRuleDestinationErrorBody](amazon_iot_device_management/errors/get_topic_rule_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_topic_rule_destinations(*, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTopicRuleDestinationsResponse, ListTopicRuleDestinationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all the topic rule destinations in your Amazon Web Services account.

Requires permission to access the ListTopicRuleDestinations action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.destinations.with_raw_response.list_topic_rule_destinations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTopicRuleDestinationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTopicRuleDestinationsErrorBody
```

**Async**

```python
result = await async_client.destinations.with_raw_response.list_topic_rule_destinations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTopicRuleDestinationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTopicRuleDestinationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | To retrieve the next set of results, the <code>nextToken</code> value from a previous response; otherwise <b>null</b> to receive the first set of results.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListTopicRuleDestinationsResponse](amazon_iot_device_management/models/list_topic_rule_destinations_response.py), [ListTopicRuleDestinationsErrorBody](amazon_iot_device_management/errors/list_topic_rule_destinations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTopicRuleDestinationsResponse](amazon_iot_device_management/models/list_topic_rule_destinations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTopicRuleDestinationsErrorBody](amazon_iot_device_management/errors/list_topic_rule_destinations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_topic_rule_destination(body: DestinationsRequestUpdateTopicRuleDestination | DestinationsRequestUpdateTopicRuleDestinationDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateTopicRuleDestinationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a topic rule destination. You use this to change the status, endpoint URL, or confirmation URL of the destination.

Requires permission to access the UpdateTopicRuleDestination action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.destinations.with_raw_response.update_topic_rule_destination(
    DestinationsRequestUpdateTopicRuleDestination(arn="some example string", status=StatusAwsIoTDestinationsApi.ENABLED)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTopicRuleDestinationErrorBody
```

**Async**

```python
result = await async_client.destinations.with_raw_response.update_topic_rule_destination(
    DestinationsRequestUpdateTopicRuleDestination(arn="some example string", status=StatusAwsIoTDestinationsApi.ENABLED)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTopicRuleDestinationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DestinationsRequestUpdateTopicRuleDestination](amazon_iot_device_management/models/destinations_request_update_topic_rule_destination.py) \| [DestinationsRequestUpdateTopicRuleDestinationDict](amazon_iot_device_management/models/destinations_request_update_topic_rule_destination.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateTopicRuleDestinationErrorBody](amazon_iot_device_management/errors/update_topic_rule_destination_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateTopicRuleDestinationErrorBody](amazon_iot_device_management/errors/update_topic_rule_destination_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Detect

> Source: [Detect](amazon_iot_device_management/apis/detect.py)

<details>
<summary><code>def cancel_detect_mitigation_actions_task(task_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], CancelDetectMitigationActionsTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a Device Defender ML Detect mitigation action.

Requires permission to access the CancelDetectMitigationActionsTask action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detect.with_raw_response.cancel_detect_mitigation_actions_task("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelDetectMitigationActionsTaskErrorBody
```

**Async**

```python
result = await async_client.detect.with_raw_response.cancel_detect_mitigation_actions_task("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelDetectMitigationActionsTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>str</code> | The unique identifier of the task. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [CancelDetectMitigationActionsTaskErrorBody](amazon_iot_device_management/errors/cancel_detect_mitigation_actions_task_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[CancelDetectMitigationActionsTaskErrorBody](amazon_iot_device_management/errors/cancel_detect_mitigation_actions_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_detect_mitigation_actions_task(task_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDetectMitigationActionsTaskResponse, DescribeDetectMitigationActionsTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a Device Defender ML Detect mitigation action.

Requires permission to access the DescribeDetectMitigationActionsTask action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detect.with_raw_response.describe_detect_mitigation_actions_task("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDetectMitigationActionsTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDetectMitigationActionsTaskErrorBody
```

**Async**

```python
result = await async_client.detect.with_raw_response.describe_detect_mitigation_actions_task("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDetectMitigationActionsTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDetectMitigationActionsTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>str</code> | The unique identifier of the task. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeDetectMitigationActionsTaskResponse](amazon_iot_device_management/models/describe_detect_mitigation_actions_task_response.py), [DescribeDetectMitigationActionsTaskErrorBody](amazon_iot_device_management/errors/describe_detect_mitigation_actions_task_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDetectMitigationActionsTaskResponse](amazon_iot_device_management/models/describe_detect_mitigation_actions_task_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeDetectMitigationActionsTaskErrorBody](amazon_iot_device_management/errors/describe_detect_mitigation_actions_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_detect_mitigation_actions_executions(*, task_id: str | None = None, violation_id: str | None = None, thing_name: str | None = None, start_time: RFC3339DateTime | None = None, end_time: RFC3339DateTime | None = None, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDetectMitigationActionsExecutionsResponse, ListDetectMitigationActionsExecutionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists mitigation actions executions for a Device Defender ML Detect Security Profile.

Requires permission to access the ListDetectMitigationActionsExecutions action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detect.with_raw_response.list_detect_mitigation_actions_executions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDetectMitigationActionsExecutionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDetectMitigationActionsExecutionsErrorBody
```

**Async**

```python
result = await async_client.detect.with_raw_response.list_detect_mitigation_actions_executions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDetectMitigationActionsExecutionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDetectMitigationActionsExecutionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>str \| None</code> | The unique identifier of the task.<br>**Default**: <code>None</code> |
| <code>violation_id</code> | <code>str \| None</code> | The unique identifier of the violation.<br>**Default**: <code>None</code> |
| <code>thing_name</code> | <code>str \| None</code> | The name of the thing whose mitigation actions are listed.<br>**Default**: <code>None</code> |
| <code>start_time</code> | <code>RFC3339DateTime \| None</code> | A filter to limit results to those found after the specified time. You must specify either the startTime and endTime or the taskId, but not both.<br>**Default**: <code>None</code> |
| <code>end_time</code> | <code>RFC3339DateTime \| None</code> | The end of the time period for which ML Detect mitigation actions executions are returned.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time. The default is 25.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListDetectMitigationActionsExecutionsResponse](amazon_iot_device_management/models/list_detect_mitigation_actions_executions_response.py), [ListDetectMitigationActionsExecutionsErrorBody](amazon_iot_device_management/errors/list_detect_mitigation_actions_executions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDetectMitigationActionsExecutionsResponse](amazon_iot_device_management/models/list_detect_mitigation_actions_executions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDetectMitigationActionsExecutionsErrorBody](amazon_iot_device_management/errors/list_detect_mitigation_actions_executions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_detect_mitigation_actions_tasks(start_time: RFC3339DateTime, end_time: RFC3339DateTime, *, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDetectMitigationActionsTasksResponse, ListDetectMitigationActionsTasksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List of Device Defender ML Detect mitigation actions tasks.

Requires permission to access the ListDetectMitigationActionsTasks action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detect.with_raw_response.list_detect_mitigation_actions_tasks(
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc), datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDetectMitigationActionsTasksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDetectMitigationActionsTasksErrorBody
```

**Async**

```python
result = await async_client.detect.with_raw_response.list_detect_mitigation_actions_tasks(
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc), datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDetectMitigationActionsTasksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDetectMitigationActionsTasksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>start_time</code> | <code>RFC3339DateTime</code> | A filter to limit results to those found after the specified time. You must specify either the startTime and endTime or the taskId, but not both. |
| <code>end_time</code> | <code>RFC3339DateTime</code> | The end of the time period for which ML Detect mitigation actions tasks are returned. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time. The default is 25.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListDetectMitigationActionsTasksResponse](amazon_iot_device_management/models/list_detect_mitigation_actions_tasks_response.py), [ListDetectMitigationActionsTasksErrorBody](amazon_iot_device_management/errors/list_detect_mitigation_actions_tasks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDetectMitigationActionsTasksResponse](amazon_iot_device_management/models/list_detect_mitigation_actions_tasks_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDetectMitigationActionsTasksErrorBody](amazon_iot_device_management/errors/list_detect_mitigation_actions_tasks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_detect_mitigation_actions_task(task_id: str, body: DetectMitigationactionsTasksRequest | DetectMitigationactionsTasksRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartDetectMitigationActionsTaskResponse, StartDetectMitigationActionsTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a Device Defender ML Detect mitigation actions task.

Requires permission to access the StartDetectMitigationActionsTask action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detect.with_raw_response.start_detect_mitigation_actions_task(
    "some example string",
    DetectMitigationactionsTasksRequest(
        target=DetectMitigationActionsTaskTarget(),
        actions=["some example string"],
        client_request_token="some example string",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartDetectMitigationActionsTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDetectMitigationActionsTaskErrorBody
```

**Async**

```python
result = await async_client.detect.with_raw_response.start_detect_mitigation_actions_task(
    "some example string",
    DetectMitigationactionsTasksRequest(
        target=DetectMitigationActionsTaskTarget(),
        actions=["some example string"],
        client_request_token="some example string",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartDetectMitigationActionsTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDetectMitigationActionsTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>str</code> | The unique identifier of the task. |
| <code>body</code> | <code>[DetectMitigationactionsTasksRequest](amazon_iot_device_management/models/detect_mitigationactions_tasks_request.py) \| [DetectMitigationactionsTasksRequestDict](amazon_iot_device_management/models/detect_mitigationactions_tasks_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[StartDetectMitigationActionsTaskResponse](amazon_iot_device_management/models/start_detect_mitigation_actions_task_response.py), [StartDetectMitigationActionsTaskErrorBody](amazon_iot_device_management/errors/start_detect_mitigation_actions_task_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartDetectMitigationActionsTaskResponse](amazon_iot_device_management/models/start_detect_mitigation_actions_task_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartDetectMitigationActionsTaskErrorBody](amazon_iot_device_management/errors/start_detect_mitigation_actions_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Dimensions

> Source: [Dimensions](amazon_iot_device_management/apis/dimensions.py)

<details>
<summary><code>def create_dimension(name: str, body: DimensionsRequest | DimensionsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDimensionResponse, CreateDimensionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a dimension that you can use to limit the scope of a metric used in a security profile for IoT Device Defender. For example, using a TOPIC_FILTER dimension, you can narrow down the scope of the metric only to MQTT topics whose name match the pattern specified in the dimension.

Requires permission to access the CreateDimension action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.dimensions.with_raw_response.create_dimension(
    "some example string",
    DimensionsRequest(string_values=["some example string"], client_request_token="some example string"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDimensionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDimensionErrorBody
```

**Async**

```python
result = await async_client.dimensions.with_raw_response.create_dimension(
    "some example string",
    DimensionsRequest(string_values=["some example string"], client_request_token="some example string"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDimensionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDimensionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | A unique identifier for the dimension. Choose something that describes the type and value to make it easy to remember what it does. |
| <code>body</code> | <code>[DimensionsRequest](amazon_iot_device_management/models/dimensions_request.py) \| [DimensionsRequestDict](amazon_iot_device_management/models/dimensions_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateDimensionResponse](amazon_iot_device_management/models/create_dimension_response.py), [CreateDimensionErrorBody](amazon_iot_device_management/errors/create_dimension_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDimensionResponse](amazon_iot_device_management/models/create_dimension_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDimensionErrorBody](amazon_iot_device_management/errors/create_dimension_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_dimension(name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteDimensionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified dimension from your Amazon Web Services accounts.

Requires permission to access the DeleteDimension action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.dimensions.with_raw_response.delete_dimension("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDimensionErrorBody
```

**Async**

```python
result = await async_client.dimensions.with_raw_response.delete_dimension("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDimensionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The unique identifier for the dimension that you want to delete. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteDimensionErrorBody](amazon_iot_device_management/errors/delete_dimension_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDimensionErrorBody](amazon_iot_device_management/errors/delete_dimension_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_dimension(name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDimensionResponse, DescribeDimensionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides details about a dimension that is defined in your Amazon Web Services accounts.

Requires permission to access the DescribeDimension action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.dimensions.with_raw_response.describe_dimension("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDimensionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDimensionErrorBody
```

**Async**

```python
result = await async_client.dimensions.with_raw_response.describe_dimension("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDimensionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDimensionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The unique identifier for the dimension. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeDimensionResponse](amazon_iot_device_management/models/describe_dimension_response.py), [DescribeDimensionErrorBody](amazon_iot_device_management/errors/describe_dimension_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDimensionResponse](amazon_iot_device_management/models/describe_dimension_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeDimensionErrorBody](amazon_iot_device_management/errors/describe_dimension_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_dimensions(*, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDimensionsResponse, ListDimensionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the set of dimensions that are defined for your Amazon Web Services accounts.

Requires permission to access the ListDimensions action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.dimensions.with_raw_response.list_dimensions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDimensionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDimensionsErrorBody
```

**Async**

```python
result = await async_client.dimensions.with_raw_response.list_dimensions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDimensionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDimensionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to retrieve at one time.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListDimensionsResponse](amazon_iot_device_management/models/list_dimensions_response.py), [ListDimensionsErrorBody](amazon_iot_device_management/errors/list_dimensions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDimensionsResponse](amazon_iot_device_management/models/list_dimensions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDimensionsErrorBody](amazon_iot_device_management/errors/list_dimensions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_dimension(name: str, body: DimensionsRequestUpdateDimension | DimensionsRequestUpdateDimensionDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateDimensionResponse, UpdateDimensionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the definition for a dimension. You cannot change the type of a dimension after it is created (you can delete it and recreate it).

Requires permission to access the UpdateDimension action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.dimensions.with_raw_response.update_dimension(
    "some example string", DimensionsRequestUpdateDimension(string_values=["some example string"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDimensionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDimensionErrorBody
```

**Async**

```python
result = await async_client.dimensions.with_raw_response.update_dimension(
    "some example string", DimensionsRequestUpdateDimension(string_values=["some example string"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDimensionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDimensionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | A unique identifier for the dimension. Choose something that describes the type and value to make it easy to remember what it does. |
| <code>body</code> | <code>[DimensionsRequestUpdateDimension](amazon_iot_device_management/models/dimensions_request_update_dimension.py) \| [DimensionsRequestUpdateDimensionDict](amazon_iot_device_management/models/dimensions_request_update_dimension.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[UpdateDimensionResponse](amazon_iot_device_management/models/update_dimension_response.py), [UpdateDimensionErrorBody](amazon_iot_device_management/errors/update_dimension_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateDimensionResponse](amazon_iot_device_management/models/update_dimension_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDimensionErrorBody](amazon_iot_device_management/errors/update_dimension_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DomainConfigurations

> Source: [DomainConfigurations](amazon_iot_device_management/apis/domain_configurations.py)

<details>
<summary><code>def create_domain_configuration(domain_configuration_name: str, body: DomainConfigurationsRequest | DomainConfigurationsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDomainConfigurationResponse, CreateDomainConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a domain configuration.

Requires permission to access the CreateDomainConfiguration action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain_configurations.with_raw_response.create_domain_configuration(
    "some example string", DomainConfigurationsRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDomainConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainConfigurationErrorBody
```

**Async**

```python
result = await async_client.domain_configurations.with_raw_response.create_domain_configuration(
    "some example string", DomainConfigurationsRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDomainConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_configuration_name</code> | <code>str</code> | The name of the domain configuration. This value must be unique to a region. |
| <code>body</code> | <code>[DomainConfigurationsRequest](amazon_iot_device_management/models/domain_configurations_request.py) \| [DomainConfigurationsRequestDict](amazon_iot_device_management/models/domain_configurations_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateDomainConfigurationResponse](amazon_iot_device_management/models/create_domain_configuration_response.py), [CreateDomainConfigurationErrorBody](amazon_iot_device_management/errors/create_domain_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDomainConfigurationResponse](amazon_iot_device_management/models/create_domain_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDomainConfigurationErrorBody](amazon_iot_device_management/errors/create_domain_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486, 487 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_domain_configuration(domain_configuration_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteDomainConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified domain configuration.

Requires permission to access the DeleteDomainConfiguration action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain_configurations.with_raw_response.delete_domain_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainConfigurationErrorBody
```

**Async**

```python
result = await async_client.domain_configurations.with_raw_response.delete_domain_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_configuration_name</code> | <code>str</code> | The name of the domain configuration to be deleted. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteDomainConfigurationErrorBody](amazon_iot_device_management/errors/delete_domain_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDomainConfigurationErrorBody](amazon_iot_device_management/errors/delete_domain_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_domain_configuration(domain_configuration_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDomainConfigurationResponse, DescribeDomainConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets summary information about a domain configuration.

Requires permission to access the DescribeDomainConfiguration action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain_configurations.with_raw_response.describe_domain_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainConfigurationErrorBody
```

**Async**

```python
result = await async_client.domain_configurations.with_raw_response.describe_domain_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDomainConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDomainConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_configuration_name</code> | <code>str</code> | The name of the domain configuration. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeDomainConfigurationResponse](amazon_iot_device_management/models/describe_domain_configuration_response.py), [DescribeDomainConfigurationErrorBody](amazon_iot_device_management/errors/describe_domain_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDomainConfigurationResponse](amazon_iot_device_management/models/describe_domain_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeDomainConfigurationErrorBody](amazon_iot_device_management/errors/describe_domain_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_domain_configurations(*, marker: str | None = None, page_size: int | None = None, service_type: ServiceTypeOrStr | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDomainConfigurationsResponse, ListDomainConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of domain configurations for the user. This list is sorted alphabetically by domain configuration name.

Requires permission to access the ListDomainConfigurations action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain_configurations.with_raw_response.list_domain_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDomainConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainConfigurationsErrorBody
```

**Async**

```python
result = await async_client.domain_configurations.with_raw_response.list_domain_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDomainConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>marker</code> | <code>str \| None</code> | The marker for the next set of results.<br>**Default**: <code>None</code> |
| <code>page_size</code> | <code>int \| None</code> | The result page size.<br>**Default**: <code>None</code> |
| <code>service_type</code> | <code>[ServiceTypeOrStr](amazon_iot_device_management/models/enums/service_type.py) \| None</code> | The type of service delivered by the endpoint.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListDomainConfigurationsResponse](amazon_iot_device_management/models/list_domain_configurations_response.py), [ListDomainConfigurationsErrorBody](amazon_iot_device_management/errors/list_domain_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDomainConfigurationsResponse](amazon_iot_device_management/models/list_domain_configurations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDomainConfigurationsErrorBody](amazon_iot_device_management/errors/list_domain_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_domain_configuration(domain_configuration_name: str, body: DomainConfigurationsRequestUpdateDomainConfiguration | DomainConfigurationsRequestUpdateDomainConfigurationDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateDomainConfigurationResponse, UpdateDomainConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates values stored in the domain configuration. Domain configurations for default endpoints can't be updated.

Requires permission to access the UpdateDomainConfiguration action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain_configurations.with_raw_response.update_domain_configuration(
    "some example string", DomainConfigurationsRequestUpdateDomainConfiguration()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDomainConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDomainConfigurationErrorBody
```

**Async**

```python
result = await async_client.domain_configurations.with_raw_response.update_domain_configuration(
    "some example string", DomainConfigurationsRequestUpdateDomainConfiguration()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDomainConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDomainConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_configuration_name</code> | <code>str</code> | The name of the domain configuration to be updated. |
| <code>body</code> | <code>[DomainConfigurationsRequestUpdateDomainConfiguration](amazon_iot_device_management/models/domain_configurations_request_update_domain_configuration.py) \| [DomainConfigurationsRequestUpdateDomainConfigurationDict](amazon_iot_device_management/models/domain_configurations_request_update_domain_configuration.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[UpdateDomainConfigurationResponse](amazon_iot_device_management/models/update_domain_configuration_response.py), [UpdateDomainConfigurationErrorBody](amazon_iot_device_management/errors/update_domain_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateDomainConfigurationResponse](amazon_iot_device_management/models/update_domain_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDomainConfigurationErrorBody](amazon_iot_device_management/errors/update_domain_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DynamicThingGroups

> Source: [DynamicThingGroups](amazon_iot_device_management/apis/dynamic_thing_groups.py)

<details>
<summary><code>def create_dynamic_thing_group(thing_group_name: str, body: DynamicThingGroupsRequest | DynamicThingGroupsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDynamicThingGroupResponse, CreateDynamicThingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a dynamic thing group.

Requires permission to access the CreateDynamicThingGroup action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.dynamic_thing_groups.with_raw_response.create_dynamic_thing_group(
    "some example string", DynamicThingGroupsRequest(query_string="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDynamicThingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDynamicThingGroupErrorBody
```

**Async**

```python
result = await async_client.dynamic_thing_groups.with_raw_response.create_dynamic_thing_group(
    "some example string", DynamicThingGroupsRequest(query_string="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDynamicThingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDynamicThingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_group_name</code> | <code>str</code> | The dynamic thing group name to create. |
| <code>body</code> | <code>[DynamicThingGroupsRequest](amazon_iot_device_management/models/dynamic_thing_groups_request.py) \| [DynamicThingGroupsRequestDict](amazon_iot_device_management/models/dynamic_thing_groups_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateDynamicThingGroupResponse](amazon_iot_device_management/models/create_dynamic_thing_group_response.py), [CreateDynamicThingGroupErrorBody](amazon_iot_device_management/errors/create_dynamic_thing_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDynamicThingGroupResponse](amazon_iot_device_management/models/create_dynamic_thing_group_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDynamicThingGroupErrorBody](amazon_iot_device_management/errors/create_dynamic_thing_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_dynamic_thing_group(thing_group_name: str, *, expected_version: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteDynamicThingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a dynamic thing group.

Requires permission to access the DeleteDynamicThingGroup action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.dynamic_thing_groups.with_raw_response.delete_dynamic_thing_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDynamicThingGroupErrorBody
```

**Async**

```python
result = await async_client.dynamic_thing_groups.with_raw_response.delete_dynamic_thing_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDynamicThingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_group_name</code> | <code>str</code> | The name of the dynamic thing group to delete. |
| <code>expected_version</code> | <code>int \| None</code> | The expected version of the dynamic thing group to delete.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteDynamicThingGroupErrorBody](amazon_iot_device_management/errors/delete_dynamic_thing_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDynamicThingGroupErrorBody](amazon_iot_device_management/errors/delete_dynamic_thing_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_dynamic_thing_group(thing_group_name: str, body: DynamicThingGroupsRequestUpdateDynamicThingGroup | DynamicThingGroupsRequestUpdateDynamicThingGroupDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateDynamicThingGroupResponse, UpdateDynamicThingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a dynamic thing group.

Requires permission to access the UpdateDynamicThingGroup action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.dynamic_thing_groups.with_raw_response.update_dynamic_thing_group(
    "some example string",
    DynamicThingGroupsRequestUpdateDynamicThingGroup(thing_group_properties=ThingGroupProperties()),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDynamicThingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDynamicThingGroupErrorBody
```

**Async**

```python
result = await async_client.dynamic_thing_groups.with_raw_response.update_dynamic_thing_group(
    "some example string",
    DynamicThingGroupsRequestUpdateDynamicThingGroup(thing_group_properties=ThingGroupProperties()),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDynamicThingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDynamicThingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_group_name</code> | <code>str</code> | The name of the dynamic thing group to update. |
| <code>body</code> | <code>[DynamicThingGroupsRequestUpdateDynamicThingGroup](amazon_iot_device_management/models/dynamic_thing_groups_request_update_dynamic_thing_group.py) \| [DynamicThingGroupsRequestUpdateDynamicThingGroupDict](amazon_iot_device_management/models/dynamic_thing_groups_request_update_dynamic_thing_group.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[UpdateDynamicThingGroupResponse](amazon_iot_device_management/models/update_dynamic_thing_group_response.py), [UpdateDynamicThingGroupErrorBody](amazon_iot_device_management/errors/update_dynamic_thing_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateDynamicThingGroupResponse](amazon_iot_device_management/models/update_dynamic_thing_group_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDynamicThingGroupErrorBody](amazon_iot_device_management/errors/update_dynamic_thing_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EffectivePolicies

> Source: [EffectivePolicies](amazon_iot_device_management/apis/effective_policies.py)

<details>
<summary><code>def get_effective_policies(body: EffectivePoliciesRequest | EffectivePoliciesRequestDict, *, thing_name: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetEffectivePoliciesResponse, GetEffectivePoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of the policies that have an effect on the authorization behavior of the specified device when it connects to the IoT device gateway.

Requires permission to access the GetEffectivePolicies action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.effective_policies.with_raw_response.get_effective_policies(EffectivePoliciesRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEffectivePoliciesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEffectivePoliciesErrorBody
```

**Async**

```python
result = await async_client.effective_policies.with_raw_response.get_effective_policies(EffectivePoliciesRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEffectivePoliciesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEffectivePoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EffectivePoliciesRequest](amazon_iot_device_management/models/effective_policies_request.py) \| [EffectivePoliciesRequestDict](amazon_iot_device_management/models/effective_policies_request.py)</code> | The request body. |
| <code>thing_name</code> | <code>str \| None</code> | The thing name.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[GetEffectivePoliciesResponse](amazon_iot_device_management/models/get_effective_policies_response.py), [GetEffectivePoliciesErrorBody](amazon_iot_device_management/errors/get_effective_policies_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetEffectivePoliciesResponse](amazon_iot_device_management/models/get_effective_policies_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetEffectivePoliciesErrorBody](amazon_iot_device_management/errors/get_effective_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Endpoint

> Source: [Endpoint](amazon_iot_device_management/apis/endpoint.py)

<details>
<summary><code>def describe_endpoint(*, endpoint_type: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeEndpointResponse, DescribeEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a unique endpoint specific to the Amazon Web Services account making the call.

Requires permission to access the DescribeEndpoint action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.endpoint.with_raw_response.describe_endpoint()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeEndpointResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEndpointErrorBody
```

**Async**

```python
result = await async_client.endpoint.with_raw_response.describe_endpoint()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeEndpointResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>endpoint_type</code> | <code>str \| None</code> | <p>The endpoint type. Valid endpoint types include:</p> <ul> <li> <p> <code>iot:Data</code> - Returns a VeriSign signed data endpoint.</p> </li> </ul> <ul> <li> <p> <code>iot:Data-ATS</code> - Returns an ATS signed data endpoint.</p> </li> </ul> <ul> <li> <p> <code>iot:CredentialProvider</code> - Returns an IoT credentials provider API endpoint.</p> </li> </ul> <ul> <li> <p> <code>iot:Jobs</code> - Returns an IoT device management Jobs API endpoint.</p> </li> </ul> <p>We strongly recommend that customers use the newer <code>iot:Data-ATS</code> endpoint type to avoid issues related to the widespread distrust of Symantec certificate authorities.</p><br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeEndpointResponse](amazon_iot_device_management/models/describe_endpoint_response.py), [DescribeEndpointErrorBody](amazon_iot_device_management/errors/describe_endpoint_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeEndpointResponse](amazon_iot_device_management/models/describe_endpoint_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeEndpointErrorBody](amazon_iot_device_management/errors/describe_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EventConfigurationsApi

> Source: [EventConfigurationsApi](amazon_iot_device_management/apis/event_configurations_api.py)

<details>
<summary><code>def describe_event_configurations(*, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeEventConfigurationsResponse, DescribeEventConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes event configurations.

Requires permission to access the DescribeEventConfigurations action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_configurations_api.with_raw_response.describe_event_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeEventConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventConfigurationsErrorBody
```

**Async**

```python
result = await async_client.event_configurations_api.with_raw_response.describe_event_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeEventConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeEventConfigurationsResponse](amazon_iot_device_management/models/describe_event_configurations_response.py), [DescribeEventConfigurationsErrorBody](amazon_iot_device_management/errors/describe_event_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeEventConfigurationsResponse](amazon_iot_device_management/models/describe_event_configurations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeEventConfigurationsErrorBody](amazon_iot_device_management/errors/describe_event_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_event_configurations(body: EventConfigurationsRequest | EventConfigurationsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateEventConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the event configurations.

Requires permission to access the UpdateEventConfigurations action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_configurations_api.with_raw_response.update_event_configurations(EventConfigurationsRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEventConfigurationsErrorBody
```

**Async**

```python
result = await async_client.event_configurations_api.with_raw_response.update_event_configurations(
    EventConfigurationsRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEventConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EventConfigurationsRequest](amazon_iot_device_management/models/event_configurations_request.py) \| [EventConfigurationsRequestDict](amazon_iot_device_management/models/event_configurations_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateEventConfigurationsErrorBody](amazon_iot_device_management/errors/update_event_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateEventConfigurationsErrorBody](amazon_iot_device_management/errors/update_event_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## FleetMetric

> Source: [FleetMetric](amazon_iot_device_management/apis/fleet_metric.py)

<details>
<summary><code>def create_fleet_metric(metric_name: str, body: FleetMetricRequest | FleetMetricRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateFleetMetricResponse, CreateFleetMetricErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a fleet metric.

Requires permission to access the CreateFleetMetric action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.fleet_metric.with_raw_response.create_fleet_metric(
    "some example string",
    FleetMetricRequest(
        query_string="some example string",
        aggregation_type=AggregationTypeFleetMetricRequest(),
        period=1,
        aggregation_field="some example string",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateFleetMetricResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFleetMetricErrorBody
```

**Async**

```python
result = await async_client.fleet_metric.with_raw_response.create_fleet_metric(
    "some example string",
    FleetMetricRequest(
        query_string="some example string",
        aggregation_type=AggregationTypeFleetMetricRequest(),
        period=1,
        aggregation_field="some example string",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateFleetMetricResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFleetMetricErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>metric_name</code> | <code>str</code> | The name of the fleet metric to create. |
| <code>body</code> | <code>[FleetMetricRequest](amazon_iot_device_management/models/fleet_metric_request.py) \| [FleetMetricRequestDict](amazon_iot_device_management/models/fleet_metric_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateFleetMetricResponse](amazon_iot_device_management/models/create_fleet_metric_response.py), [CreateFleetMetricErrorBody](amazon_iot_device_management/errors/create_fleet_metric_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateFleetMetricResponse](amazon_iot_device_management/models/create_fleet_metric_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateFleetMetricErrorBody](amazon_iot_device_management/errors/create_fleet_metric_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486, 487, 488, 489, 490 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_fleet_metric(metric_name: str, *, expected_version: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteFleetMetricErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified fleet metric. Returns successfully with no error if the deletion is successful or you specify a fleet metric that doesn't exist.

Requires permission to access the DeleteFleetMetric action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.fleet_metric.with_raw_response.delete_fleet_metric("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFleetMetricErrorBody
```

**Async**

```python
result = await async_client.fleet_metric.with_raw_response.delete_fleet_metric("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFleetMetricErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>metric_name</code> | <code>str</code> | The name of the fleet metric to delete. |
| <code>expected_version</code> | <code>int \| None</code> | The expected version of the fleet metric to delete.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [DeleteFleetMetricErrorBody](amazon_iot_device_management/errors/delete_fleet_metric_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteFleetMetricErrorBody](amazon_iot_device_management/errors/delete_fleet_metric_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_fleet_metric(metric_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeFleetMetricResponse, DescribeFleetMetricErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the specified fleet metric.

Requires permission to access the DescribeFleetMetric action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.fleet_metric.with_raw_response.describe_fleet_metric("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeFleetMetricResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetMetricErrorBody
```

**Async**

```python
result = await async_client.fleet_metric.with_raw_response.describe_fleet_metric("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeFleetMetricResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFleetMetricErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>metric_name</code> | <code>str</code> | The name of the fleet metric to describe. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeFleetMetricResponse](amazon_iot_device_management/models/describe_fleet_metric_response.py), [DescribeFleetMetricErrorBody](amazon_iot_device_management/errors/describe_fleet_metric_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeFleetMetricResponse](amazon_iot_device_management/models/describe_fleet_metric_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeFleetMetricErrorBody](amazon_iot_device_management/errors/describe_fleet_metric_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_fleet_metric(metric_name: str, body: FleetMetricRequestUpdateFleetMetric | FleetMetricRequestUpdateFleetMetricDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateFleetMetricErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the data for a fleet metric.

Requires permission to access the UpdateFleetMetric action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.fleet_metric.with_raw_response.update_fleet_metric(
    "some example string", FleetMetricRequestUpdateFleetMetric(index_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFleetMetricErrorBody
```

**Async**

```python
result = await async_client.fleet_metric.with_raw_response.update_fleet_metric(
    "some example string", FleetMetricRequestUpdateFleetMetric(index_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFleetMetricErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>metric_name</code> | <code>str</code> | The name of the fleet metric to update. |
| <code>body</code> | <code>[FleetMetricRequestUpdateFleetMetric](amazon_iot_device_management/models/fleet_metric_request_update_fleet_metric.py) \| [FleetMetricRequestUpdateFleetMetricDict](amazon_iot_device_management/models/fleet_metric_request_update_fleet_metric.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [UpdateFleetMetricErrorBody](amazon_iot_device_management/errors/update_fleet_metric_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateFleetMetricErrorBody](amazon_iot_device_management/errors/update_fleet_metric_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486, 487, 488, 489 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## FleetMetrics

> Source: [FleetMetrics](amazon_iot_device_management/apis/fleet_metrics.py)

<details>
<summary><code>def list_fleet_metrics(*, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListFleetMetricsResponse, ListFleetMetricsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all your fleet metrics.

Requires permission to access the ListFleetMetrics action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.fleet_metrics.with_raw_response.list_fleet_metrics()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFleetMetricsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFleetMetricsErrorBody
```

**Async**

```python
result = await async_client.fleet_metrics.with_raw_response.list_fleet_metrics()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFleetMetricsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFleetMetricsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | To retrieve the next set of results, the <code>nextToken</code> value from a previous response; otherwise <code>null</code> to receive the first set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in this operation.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListFleetMetricsResponse](amazon_iot_device_management/models/list_fleet_metrics_response.py), [ListFleetMetricsErrorBody](amazon_iot_device_management/errors/list_fleet_metrics_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListFleetMetricsResponse](amazon_iot_device_management/models/list_fleet_metrics_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListFleetMetricsErrorBody](amazon_iot_device_management/errors/list_fleet_metrics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Indexing

> Source: [Indexing](amazon_iot_device_management/apis/indexing.py)

<details>
<summary><code>def get_indexing_configuration(*, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetIndexingConfigurationResponse, GetIndexingConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the indexing configuration.

Requires permission to access the GetIndexingConfiguration action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.indexing.with_raw_response.get_indexing_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIndexingConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIndexingConfigurationErrorBody
```

**Async**

```python
result = await async_client.indexing.with_raw_response.get_indexing_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIndexingConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIndexingConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[GetIndexingConfigurationResponse](amazon_iot_device_management/models/get_indexing_configuration_response.py), [GetIndexingConfigurationErrorBody](amazon_iot_device_management/errors/get_indexing_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetIndexingConfigurationResponse](amazon_iot_device_management/models/get_indexing_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetIndexingConfigurationErrorBody](amazon_iot_device_management/errors/get_indexing_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_indexing_configuration(body: IndexingConfigRequest | IndexingConfigRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateIndexingConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the search configuration.

Requires permission to access the UpdateIndexingConfiguration action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.indexing.with_raw_response.update_indexing_configuration(IndexingConfigRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIndexingConfigurationErrorBody
```

**Async**

```python
result = await async_client.indexing.with_raw_response.update_indexing_configuration(IndexingConfigRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIndexingConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[IndexingConfigRequest](amazon_iot_device_management/models/indexing_config_request.py) \| [IndexingConfigRequestDict](amazon_iot_device_management/models/indexing_config_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateIndexingConfigurationErrorBody](amazon_iot_device_management/errors/update_indexing_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateIndexingConfigurationErrorBody](amazon_iot_device_management/errors/update_indexing_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Indices

> Source: [Indices](amazon_iot_device_management/apis/indices.py)

<details>
<summary><code>def describe_index(index_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeIndexResponse, DescribeIndexErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a search index.

Requires permission to access the DescribeIndex action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.indices.with_raw_response.describe_index("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeIndexResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeIndexErrorBody
```

**Async**

```python
result = await async_client.indices.with_raw_response.describe_index("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeIndexResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeIndexErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>index_name</code> | <code>str</code> | The index name. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeIndexResponse](amazon_iot_device_management/models/describe_index_response.py), [DescribeIndexErrorBody](amazon_iot_device_management/errors/describe_index_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeIndexResponse](amazon_iot_device_management/models/describe_index_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeIndexErrorBody](amazon_iot_device_management/errors/describe_index_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_buckets_aggregation(body: IndicesBucketsRequest | IndicesBucketsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetBucketsAggregationResponse, GetBucketsAggregationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Aggregates on indexed data with search queries pertaining to particular fields.

Requires permission to access the GetBucketsAggregation action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.indices.with_raw_response.get_buckets_aggregation(
    IndicesBucketsRequest(
        query_string="some example string",
        aggregation_field="some example string",
        buckets_aggregation_type=BucketsAggregationType(),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetBucketsAggregationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBucketsAggregationErrorBody
```

**Async**

```python
result = await async_client.indices.with_raw_response.get_buckets_aggregation(
    IndicesBucketsRequest(
        query_string="some example string",
        aggregation_field="some example string",
        buckets_aggregation_type=BucketsAggregationType(),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetBucketsAggregationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBucketsAggregationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[IndicesBucketsRequest](amazon_iot_device_management/models/indices_buckets_request.py) \| [IndicesBucketsRequestDict](amazon_iot_device_management/models/indices_buckets_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[GetBucketsAggregationResponse](amazon_iot_device_management/models/get_buckets_aggregation_response.py), [GetBucketsAggregationErrorBody](amazon_iot_device_management/errors/get_buckets_aggregation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetBucketsAggregationResponse](amazon_iot_device_management/models/get_buckets_aggregation_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetBucketsAggregationErrorBody](amazon_iot_device_management/errors/get_buckets_aggregation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486, 487, 488 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_cardinality(body: IndicesCardinalityRequest | IndicesCardinalityRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCardinalityResponse, GetCardinalityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the approximate count of unique values that match the query.

Requires permission to access the GetCardinality action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.indices.with_raw_response.get_cardinality(IndicesCardinalityRequest(query_string="some example string"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCardinalityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCardinalityErrorBody
```

**Async**

```python
result = await async_client.indices.with_raw_response.get_cardinality(
    IndicesCardinalityRequest(query_string="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCardinalityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCardinalityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[IndicesCardinalityRequest](amazon_iot_device_management/models/indices_cardinality_request.py) \| [IndicesCardinalityRequestDict](amazon_iot_device_management/models/indices_cardinality_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[GetCardinalityResponse](amazon_iot_device_management/models/get_cardinality_response.py), [GetCardinalityErrorBody](amazon_iot_device_management/errors/get_cardinality_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCardinalityResponse](amazon_iot_device_management/models/get_cardinality_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCardinalityErrorBody](amazon_iot_device_management/errors/get_cardinality_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486, 487, 488 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_percentiles(body: IndicesPercentilesRequest | IndicesPercentilesRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPercentilesResponse, GetPercentilesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Groups the aggregated values that match the query into percentile groupings. The default percentile groupings are: 1,5,25,50,75,95,99, although you can specify your own when you call GetPercentiles. This function returns a value for each percentile group specified (or the default percentile groupings). The percentile group "1" contains the aggregated field value that occurs in approximately one percent of the values that match the query. The percentile group "5" contains the aggregated field value that occurs in approximately five percent of the values that match the query, and so on. The result is an approximation, the more values that match the query, the more accurate the percentile values.

Requires permission to access the GetPercentiles action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.indices.with_raw_response.get_percentiles(IndicesPercentilesRequest(query_string="some example string"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPercentilesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPercentilesErrorBody
```

**Async**

```python
result = await async_client.indices.with_raw_response.get_percentiles(
    IndicesPercentilesRequest(query_string="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPercentilesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPercentilesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[IndicesPercentilesRequest](amazon_iot_device_management/models/indices_percentiles_request.py) \| [IndicesPercentilesRequestDict](amazon_iot_device_management/models/indices_percentiles_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[GetPercentilesResponse](amazon_iot_device_management/models/get_percentiles_response.py), [GetPercentilesErrorBody](amazon_iot_device_management/errors/get_percentiles_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPercentilesResponse](amazon_iot_device_management/models/get_percentiles_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPercentilesErrorBody](amazon_iot_device_management/errors/get_percentiles_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486, 487, 488 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_statistics(body: IndicesStatisticsRequest | IndicesStatisticsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetStatisticsResponse, GetStatisticsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the count, average, sum, minimum, maximum, sum of squares, variance, and standard deviation for the specified aggregated field. If the aggregation field is of type String, only the count statistic is returned.

Requires permission to access the GetStatistics action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.indices.with_raw_response.get_statistics(IndicesStatisticsRequest(query_string="some example string"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStatisticsErrorBody
```

**Async**

```python
result = await async_client.indices.with_raw_response.get_statistics(
    IndicesStatisticsRequest(query_string="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStatisticsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStatisticsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[IndicesStatisticsRequest](amazon_iot_device_management/models/indices_statistics_request.py) \| [IndicesStatisticsRequestDict](amazon_iot_device_management/models/indices_statistics_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[GetStatisticsResponse](amazon_iot_device_management/models/get_statistics_response.py), [GetStatisticsErrorBody](amazon_iot_device_management/errors/get_statistics_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetStatisticsResponse](amazon_iot_device_management/models/get_statistics_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetStatisticsErrorBody](amazon_iot_device_management/errors/get_statistics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486, 487, 488 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_indices(*, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListIndicesResponse, ListIndicesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the search indices.

Requires permission to access the ListIndices action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.indices.with_raw_response.list_indices()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIndicesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIndicesErrorBody
```

**Async**

```python
result = await async_client.indices.with_raw_response.list_indices()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIndicesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIndicesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The token used to get the next set of results, or <code>null</code> if there are no additional results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListIndicesResponse](amazon_iot_device_management/models/list_indices_response.py), [ListIndicesErrorBody](amazon_iot_device_management/errors/list_indices_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListIndicesResponse](amazon_iot_device_management/models/list_indices_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListIndicesErrorBody](amazon_iot_device_management/errors/list_indices_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_index(body: IndicesSearchRequest | IndicesSearchRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SearchIndexResponse, SearchIndexErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The query search index.

Requires permission to access the SearchIndex action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.indices.with_raw_response.search_index(IndicesSearchRequest(query_string="some example string"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchIndexResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchIndexErrorBody
```

**Async**

```python
result = await async_client.indices.with_raw_response.search_index(
    IndicesSearchRequest(query_string="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchIndexResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchIndexErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[IndicesSearchRequest](amazon_iot_device_management/models/indices_search_request.py) \| [IndicesSearchRequestDict](amazon_iot_device_management/models/indices_search_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[SearchIndexResponse](amazon_iot_device_management/models/search_index_response.py), [SearchIndexErrorBody](amazon_iot_device_management/errors/search_index_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SearchIndexResponse](amazon_iot_device_management/models/search_index_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[SearchIndexErrorBody](amazon_iot_device_management/errors/search_index_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486, 487 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## JobTemplates

> Source: [JobTemplates](amazon_iot_device_management/apis/job_templates.py)

<details>
<summary><code>def create_job_template(job_template_id: str, body: JobTemplatesRequest | JobTemplatesRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateJobTemplateResponse, CreateJobTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a job template.

Requires permission to access the CreateJobTemplate action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.job_templates.with_raw_response.create_job_template(
    "some example string", JobTemplatesRequest(description="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateJobTemplateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateJobTemplateErrorBody
```

**Async**

```python
result = await async_client.job_templates.with_raw_response.create_job_template(
    "some example string", JobTemplatesRequest(description="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateJobTemplateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateJobTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_template_id</code> | <code>str</code> | A unique identifier for the job template. We recommend using a UUID. Alpha-numeric characters, "-", and "_" are valid for use here. |
| <code>body</code> | <code>[JobTemplatesRequest](amazon_iot_device_management/models/job_templates_request.py) \| [JobTemplatesRequestDict](amazon_iot_device_management/models/job_templates_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateJobTemplateResponse](amazon_iot_device_management/models/create_job_template_response.py), [CreateJobTemplateErrorBody](amazon_iot_device_management/errors/create_job_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateJobTemplateResponse](amazon_iot_device_management/models/create_job_template_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateJobTemplateErrorBody](amazon_iot_device_management/errors/create_job_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_job_template(job_template_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteJobTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified job template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.job_templates.with_raw_response.delete_job_template("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteJobTemplateErrorBody
```

**Async**

```python
result = await async_client.job_templates.with_raw_response.delete_job_template("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteJobTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_template_id</code> | <code>str</code> | The unique identifier of the job template to delete. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [DeleteJobTemplateErrorBody](amazon_iot_device_management/errors/delete_job_template_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteJobTemplateErrorBody](amazon_iot_device_management/errors/delete_job_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_job_template(job_template_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeJobTemplateResponse, DescribeJobTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a job template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.job_templates.with_raw_response.describe_job_template("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeJobTemplateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeJobTemplateErrorBody
```

**Async**

```python
result = await async_client.job_templates.with_raw_response.describe_job_template("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeJobTemplateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeJobTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_template_id</code> | <code>str</code> | The unique identifier of the job template. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeJobTemplateResponse](amazon_iot_device_management/models/describe_job_template_response.py), [DescribeJobTemplateErrorBody](amazon_iot_device_management/errors/describe_job_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeJobTemplateResponse](amazon_iot_device_management/models/describe_job_template_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeJobTemplateErrorBody](amazon_iot_device_management/errors/describe_job_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_job_templates(*, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListJobTemplatesResponse, ListJobTemplatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of job templates.

Requires permission to access the ListJobTemplates action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.job_templates.with_raw_response.list_job_templates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListJobTemplatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListJobTemplatesErrorBody
```

**Async**

```python
result = await async_client.job_templates.with_raw_response.list_job_templates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListJobTemplatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListJobTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in the list.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token to use to return the next set of results in the list.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListJobTemplatesResponse](amazon_iot_device_management/models/list_job_templates_response.py), [ListJobTemplatesErrorBody](amazon_iot_device_management/errors/list_job_templates_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListJobTemplatesResponse](amazon_iot_device_management/models/list_job_templates_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListJobTemplatesErrorBody](amazon_iot_device_management/errors/list_job_templates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Jobs

> Source: [Jobs](amazon_iot_device_management/apis/jobs.py)

<details>
<summary><code>def associate_targets_with_job(job_id: str, body: JobsTargetsRequest | JobsTargetsRequestDict, *, namespace_id: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AssociateTargetsWithJobResponse, AssociateTargetsWithJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a group with a continuous job. The following criteria must be met:

The job must have been created with the targetSelection field set to "CONTINUOUS".

The job status must currently be "IN_PROGRESS".

The total number of targets associated with a job must not exceed 100.

Requires permission to access the AssociateTargetsWithJob action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.jobs.with_raw_response.associate_targets_with_job(
    "some example string", JobsTargetsRequest(targets=["some example string"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateTargetsWithJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateTargetsWithJobErrorBody
```

**Async**

```python
result = await async_client.jobs.with_raw_response.associate_targets_with_job(
    "some example string", JobsTargetsRequest(targets=["some example string"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateTargetsWithJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateTargetsWithJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | The unique identifier you assigned to this job when it was created. |
| <code>body</code> | <code>[JobsTargetsRequest](amazon_iot_device_management/models/jobs_targets_request.py) \| [JobsTargetsRequestDict](amazon_iot_device_management/models/jobs_targets_request.py)</code> | The request body. |
| <code>namespace_id</code> | <code>str \| None</code> | <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain the value in the following format.</p> <p> <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p> <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note><br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[AssociateTargetsWithJobResponse](amazon_iot_device_management/models/associate_targets_with_job_response.py), [AssociateTargetsWithJobErrorBody](amazon_iot_device_management/errors/associate_targets_with_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AssociateTargetsWithJobResponse](amazon_iot_device_management/models/associate_targets_with_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AssociateTargetsWithJobErrorBody](amazon_iot_device_management/errors/associate_targets_with_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def cancel_job(job_id: str, body: JobsCancelRequest | JobsCancelRequestDict, *, force: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CancelJobResponse, CancelJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a job.

Requires permission to access the CancelJob action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.jobs.with_raw_response.cancel_job("some example string", JobsCancelRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelJobErrorBody
```

**Async**

```python
result = await async_client.jobs.with_raw_response.cancel_job("some example string", JobsCancelRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | The unique identifier you assigned to this job when it was created. |
| <code>body</code> | <code>[JobsCancelRequest](amazon_iot_device_management/models/jobs_cancel_request.py) \| [JobsCancelRequestDict](amazon_iot_device_management/models/jobs_cancel_request.py)</code> | The request body. |
| <code>force</code> | <code>bool \| None</code> | <p>(Optional) If <code>true</code> job executions with status "IN_PROGRESS" and "QUEUED" are canceled, otherwise only job executions with status "QUEUED" are canceled. The default is <code>false</code>.</p> <p>Canceling a job which is "IN_PROGRESS", will cause a device which is executing the job to be unable to update the job execution status. Use caution and ensure that each device executing a job which is canceled is able to recover to a valid state.</p><br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CancelJobResponse](amazon_iot_device_management/models/cancel_job_response.py), [CancelJobErrorBody](amazon_iot_device_management/errors/cancel_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CancelJobResponse](amazon_iot_device_management/models/cancel_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CancelJobErrorBody](amazon_iot_device_management/errors/cancel_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_job(job_id: str, body: JobsRequest | JobsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateJobResponse, CreateJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a job.

Requires permission to access the CreateJob action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.jobs.with_raw_response.create_job("some example string", JobsRequest(targets=["some example string"]))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateJobErrorBody
```

**Async**

```python
result = await async_client.jobs.with_raw_response.create_job(
    "some example string", JobsRequest(targets=["some example string"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | A job identifier which must be unique for your Amazon Web Services account. We recommend using a UUID. Alpha-numeric characters, "-" and "_" are valid for use here. |
| <code>body</code> | <code>[JobsRequest](amazon_iot_device_management/models/jobs_request.py) \| [JobsRequestDict](amazon_iot_device_management/models/jobs_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateJobResponse](amazon_iot_device_management/models/create_job_response.py), [CreateJobErrorBody](amazon_iot_device_management/errors/create_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateJobResponse](amazon_iot_device_management/models/create_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateJobErrorBody](amazon_iot_device_management/errors/create_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_job(job_id: str, *, force: bool | None = None, namespace_id: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a job and its related job executions.

Deleting a job may take time, depending on the number of job executions created for the job and various other factors. While the job is being deleted, the status of the job will be shown as "DELETION_IN_PROGRESS". Attempting to delete or cancel a job whose status is already "DELETION_IN_PROGRESS" will result in an error.

Only 10 jobs may have status "DELETION_IN_PROGRESS" at the same time, or a LimitExceededException will occur.

Requires permission to access the DeleteJob action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.jobs.with_raw_response.delete_job("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteJobErrorBody
```

**Async**

```python
result = await async_client.jobs.with_raw_response.delete_job("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | <p>The ID of the job to be deleted.</p> <p>After a job deletion is completed, you may reuse this jobId when you create a new job. However, this is not recommended, and you must ensure that your devices are not using the jobId to refer to the deleted job.</p> |
| <code>force</code> | <code>bool \| None</code> | <p>(Optional) When true, you can delete a job which is "IN_PROGRESS". Otherwise, you can only delete a job which is in a terminal state ("COMPLETED" or "CANCELED") or an exception will occur. The default is false.</p> <note> <p>Deleting a job which is "IN_PROGRESS", will cause a device which is executing the job to be unable to access job information or update the job execution status. Use caution and ensure that each device executing a job which is deleted is able to recover to a valid state.</p> </note><br>**Default**: <code>None</code> |
| <code>namespace_id</code> | <code>str \| None</code> | <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain the value in the following format.</p> <p> <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p> <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note><br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [DeleteJobErrorBody](amazon_iot_device_management/errors/delete_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteJobErrorBody](amazon_iot_device_management/errors/delete_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_job(job_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeJobResponse, DescribeJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a job.

Requires permission to access the DescribeJob action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.jobs.with_raw_response.describe_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeJobErrorBody
```

**Async**

```python
result = await async_client.jobs.with_raw_response.describe_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | The unique identifier you assigned to this job when it was created. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeJobResponse](amazon_iot_device_management/models/describe_job_response.py), [DescribeJobErrorBody](amazon_iot_device_management/errors/describe_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeJobResponse](amazon_iot_device_management/models/describe_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeJobErrorBody](amazon_iot_device_management/errors/describe_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_job_document(job_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetJobDocumentResponse, GetJobDocumentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a job document.

Requires permission to access the GetJobDocument action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.jobs.with_raw_response.get_job_document("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetJobDocumentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetJobDocumentErrorBody
```

**Async**

```python
result = await async_client.jobs.with_raw_response.get_job_document("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetJobDocumentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetJobDocumentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | The unique identifier you assigned to this job when it was created. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[GetJobDocumentResponse](amazon_iot_device_management/models/get_job_document_response.py), [GetJobDocumentErrorBody](amazon_iot_device_management/errors/get_job_document_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetJobDocumentResponse](amazon_iot_device_management/models/get_job_document_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetJobDocumentErrorBody](amazon_iot_device_management/errors/get_job_document_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_job_executions_for_job(job_id: str, *, status: JobExecutionStatusOrStr | None = None, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListJobExecutionsForJobResponse, ListJobExecutionsForJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the job executions for a job.

Requires permission to access the ListJobExecutionsForJob action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.jobs.with_raw_response.list_job_executions_for_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListJobExecutionsForJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListJobExecutionsForJobErrorBody
```

**Async**

```python
result = await async_client.jobs.with_raw_response.list_job_executions_for_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListJobExecutionsForJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListJobExecutionsForJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | The unique identifier you assigned to this job when it was created. |
| <code>status</code> | <code>[JobExecutionStatusOrStr](amazon_iot_device_management/models/enums/job_execution_status.py) \| None</code> | The status of the job.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to be returned per request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListJobExecutionsForJobResponse](amazon_iot_device_management/models/list_job_executions_for_job_response.py), [ListJobExecutionsForJobErrorBody](amazon_iot_device_management/errors/list_job_executions_for_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListJobExecutionsForJobResponse](amazon_iot_device_management/models/list_job_executions_for_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListJobExecutionsForJobErrorBody](amazon_iot_device_management/errors/list_job_executions_for_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_jobs(*, status: JobStatusOrStr | None = None, target_selection: TargetSelectionOrStr | None = None, max_results: int | None = None, next_token: str | None = None, thing_group_name: str | None = None, thing_group_id: str | None = None, namespace_id: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListJobsResponse, ListJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists jobs.

Requires permission to access the ListJobs action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.jobs.with_raw_response.list_jobs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListJobsErrorBody
```

**Async**

```python
result = await async_client.jobs.with_raw_response.list_jobs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>[JobStatusOrStr](amazon_iot_device_management/models/enums/job_status.py) \| None</code> | An optional filter that lets you search for jobs that have the specified status.<br>**Default**: <code>None</code> |
| <code>target_selection</code> | <code>[TargetSelectionOrStr](amazon_iot_device_management/models/enums/target_selection.py) \| None</code> | <p>Specifies whether the job will continue to run (CONTINUOUS), or will be complete after all those things specified as targets have completed the job (SNAPSHOT). If continuous, the job may also be run on a thing when a change is detected in a target. For example, a job will run on a thing when the thing is added to a target group, even after the job was completed by all things originally in the group. </p> <note> <p>We recommend that you use continuous jobs instead of snapshot jobs for dynamic thing group targets. By using continuous jobs, devices that join the group receive the job execution even after the job has been created.</p> </note><br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return per request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>thing_group_name</code> | <code>str \| None</code> | A filter that limits the returned jobs to those for the specified group.<br>**Default**: <code>None</code> |
| <code>thing_group_id</code> | <code>str \| None</code> | A filter that limits the returned jobs to those for the specified group.<br>**Default**: <code>None</code> |
| <code>namespace_id</code> | <code>str \| None</code> | <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain the value in the following format.</p> <p> <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p> <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note><br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListJobsResponse](amazon_iot_device_management/models/list_jobs_response.py), [ListJobsErrorBody](amazon_iot_device_management/errors/list_jobs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListJobsResponse](amazon_iot_device_management/models/list_jobs_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListJobsErrorBody](amazon_iot_device_management/errors/list_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_job(job_id: str, body: JobsRequestUpdateJob | JobsRequestUpdateJobDict, *, namespace_id: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates supported fields of the specified job.

Requires permission to access the UpdateJob action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.jobs.with_raw_response.update_job("some example string", JobsRequestUpdateJob())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateJobErrorBody
```

**Async**

```python
result = await async_client.jobs.with_raw_response.update_job("some example string", JobsRequestUpdateJob())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | The ID of the job to be updated. |
| <code>body</code> | <code>[JobsRequestUpdateJob](amazon_iot_device_management/models/jobs_request_update_job.py) \| [JobsRequestUpdateJobDict](amazon_iot_device_management/models/jobs_request_update_job.py)</code> | The request body. |
| <code>namespace_id</code> | <code>str \| None</code> | <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain the value in the following format.</p> <p> <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p> <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note><br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [UpdateJobErrorBody](amazon_iot_device_management/errors/update_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateJobErrorBody](amazon_iot_device_management/errors/update_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## KeysAndCertificate

> Source: [KeysAndCertificate](amazon_iot_device_management/apis/keys_and_certificate.py)

<details>
<summary><code>def create_keys_and_certificate(*, set_as_active: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateKeysAndCertificateResponse, CreateKeysAndCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a 2048-bit RSA key pair and issues an X.509 certificate using the issued public key. You can also call CreateKeysAndCertificate over MQTT from a device, for more information, see Provisioning MQTT API.

Note This is the only time IoT issues the private key for this certificate, so it is important to keep it in a secure location.

Requires permission to access the CreateKeysAndCertificate action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keys_and_certificate.with_raw_response.create_keys_and_certificate()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateKeysAndCertificateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateKeysAndCertificateErrorBody
```

**Async**

```python
result = await async_client.keys_and_certificate.with_raw_response.create_keys_and_certificate()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateKeysAndCertificateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateKeysAndCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>set_as_active</code> | <code>bool \| None</code> | Specifies whether the certificate is active.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateKeysAndCertificateResponse](amazon_iot_device_management/models/create_keys_and_certificate_response.py), [CreateKeysAndCertificateErrorBody](amazon_iot_device_management/errors/create_keys_and_certificate_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateKeysAndCertificateResponse](amazon_iot_device_management/models/create_keys_and_certificate_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateKeysAndCertificateErrorBody](amazon_iot_device_management/errors/create_keys_and_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LoggingOptionsApi

> Source: [LoggingOptionsApi](amazon_iot_device_management/apis/logging_options_api.py)

<details>
<summary><code>def get_logging_options(*, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetLoggingOptionsResponse, GetLoggingOptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the logging options.

NOTE: use of this command is not recommended. Use GetV2LoggingOptions instead.

Requires permission to access the GetLoggingOptions action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.logging_options_api.with_raw_response.get_logging_options()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLoggingOptionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLoggingOptionsErrorBody
```

**Async**

```python
result = await async_client.logging_options_api.with_raw_response.get_logging_options()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLoggingOptionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLoggingOptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[GetLoggingOptionsResponse](amazon_iot_device_management/models/get_logging_options_response.py), [GetLoggingOptionsErrorBody](amazon_iot_device_management/errors/get_logging_options_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetLoggingOptionsResponse](amazon_iot_device_management/models/get_logging_options_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetLoggingOptionsErrorBody](amazon_iot_device_management/errors/get_logging_options_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_logging_options(body: LoggingOptionsRequest | LoggingOptionsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetLoggingOptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the logging options.

NOTE: use of this command is not recommended. Use SetV2LoggingOptions instead.

Requires permission to access the SetLoggingOptions action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.logging_options_api.with_raw_response.set_logging_options(
    LoggingOptionsRequest(logging_options_payload=LoggingOptionsPayload())
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetLoggingOptionsErrorBody
```

**Async**

```python
result = await async_client.logging_options_api.with_raw_response.set_logging_options(
    LoggingOptionsRequest(logging_options_payload=LoggingOptionsPayload())
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetLoggingOptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[LoggingOptionsRequest](amazon_iot_device_management/models/logging_options_request.py) \| [LoggingOptionsRequestDict](amazon_iot_device_management/models/logging_options_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [SetLoggingOptionsErrorBody](amazon_iot_device_management/errors/set_logging_options_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetLoggingOptionsErrorBody](amazon_iot_device_management/errors/set_logging_options_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ManagedJobTemplates

> Source: [ManagedJobTemplates](amazon_iot_device_management/apis/managed_job_templates.py)

<details>
<summary><code>def describe_managed_job_template(template_name: str, *, template_version: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeManagedJobTemplateResponse, DescribeManagedJobTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

View details of a managed job template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.managed_job_templates.with_raw_response.describe_managed_job_template("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeManagedJobTemplateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeManagedJobTemplateErrorBody
```

**Async**

```python
result = await async_client.managed_job_templates.with_raw_response.describe_managed_job_template("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeManagedJobTemplateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeManagedJobTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>template_name</code> | <code>str</code> | The unique name of a managed job template, which is required. |
| <code>template_version</code> | <code>str \| None</code> | An optional parameter to specify version of a managed template. If not specified, the pre-defined default version is returned.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeManagedJobTemplateResponse](amazon_iot_device_management/models/describe_managed_job_template_response.py), [DescribeManagedJobTemplateErrorBody](amazon_iot_device_management/errors/describe_managed_job_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeManagedJobTemplateResponse](amazon_iot_device_management/models/describe_managed_job_template_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeManagedJobTemplateErrorBody](amazon_iot_device_management/errors/describe_managed_job_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_managed_job_templates(*, template_name: str | None = None, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListManagedJobTemplatesResponse, ListManagedJobTemplatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of managed job templates.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.managed_job_templates.with_raw_response.list_managed_job_templates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListManagedJobTemplatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListManagedJobTemplatesErrorBody
```

**Async**

```python
result = await async_client.managed_job_templates.with_raw_response.list_managed_job_templates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListManagedJobTemplatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListManagedJobTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>template_name</code> | <code>str \| None</code> | An optional parameter for template name. If specified, only the versions of the managed job templates that have the specified template name will be returned.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Maximum number of entries that can be returned.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListManagedJobTemplatesResponse](amazon_iot_device_management/models/list_managed_job_templates_response.py), [ListManagedJobTemplatesErrorBody](amazon_iot_device_management/errors/list_managed_job_templates_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListManagedJobTemplatesResponse](amazon_iot_device_management/models/list_managed_job_templates_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListManagedJobTemplatesErrorBody](amazon_iot_device_management/errors/list_managed_job_templates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MetricValues

> Source: [MetricValues](amazon_iot_device_management/apis/metric_values.py)

<details>
<summary><code>def list_metric_values(thing_name: str, metric_name: str, start_time: RFC3339DateTime, end_time: RFC3339DateTime, *, dimension_name: str | None = None, dimension_value_operator: DimensionValueOperatorOrStr | None = None, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListMetricValuesResponse, ListMetricValuesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the values reported for an IoT Device Defender metric (device-side metric, cloud-side metric, or custom metric) by the given thing during the specified time period.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metric_values.with_raw_response.list_metric_values(
    "some example string",
    "some example string",
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMetricValuesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMetricValuesErrorBody
```

**Async**

```python
result = await async_client.metric_values.with_raw_response.list_metric_values(
    "some example string",
    "some example string",
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMetricValuesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMetricValuesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_name</code> | <code>str</code> | The name of the thing for which security profile metric values are returned. |
| <code>metric_name</code> | <code>str</code> | The name of the security profile metric for which values are returned. |
| <code>start_time</code> | <code>RFC3339DateTime</code> | The start of the time period for which metric values are returned. |
| <code>end_time</code> | <code>RFC3339DateTime</code> | The end of the time period for which metric values are returned. |
| <code>dimension_name</code> | <code>str \| None</code> | The dimension name.<br>**Default**: <code>None</code> |
| <code>dimension_value_operator</code> | <code>[DimensionValueOperatorOrStr](amazon_iot_device_management/models/enums/dimension_value_operator.py) \| None</code> | The dimension value operator.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListMetricValuesResponse](amazon_iot_device_management/models/list_metric_values_response.py), [ListMetricValuesErrorBody](amazon_iot_device_management/errors/list_metric_values_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListMetricValuesResponse](amazon_iot_device_management/models/list_metric_values_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListMetricValuesErrorBody](amazon_iot_device_management/errors/list_metric_values_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Mitigationactions

> Source: [Mitigationactions](amazon_iot_device_management/apis/mitigationactions.py)

<details>
<summary><code>def create_mitigation_action(action_name: str, body: MitigationactionsActionsRequest | MitigationactionsActionsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateMitigationActionResponse, CreateMitigationActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Defines an action that can be applied to audit findings by using StartAuditMitigationActionsTask. Only certain types of mitigation actions can be applied to specific check names. For more information, see Mitigation actions. Each mitigation action can apply only one type of change.

Requires permission to access the CreateMitigationAction action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mitigationactions.with_raw_response.create_mitigation_action(
    "some example string",
    MitigationactionsActionsRequest(role_arn="some example string", action_params=MitigationActionParams()),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMitigationActionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMitigationActionErrorBody
```

**Async**

```python
result = await async_client.mitigationactions.with_raw_response.create_mitigation_action(
    "some example string",
    MitigationactionsActionsRequest(role_arn="some example string", action_params=MitigationActionParams()),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateMitigationActionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMitigationActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>action_name</code> | <code>str</code> | A friendly name for the action. Choose a friendly name that accurately describes the action (for example, <code>EnableLoggingAction</code>). |
| <code>body</code> | <code>[MitigationactionsActionsRequest](amazon_iot_device_management/models/mitigationactions_actions_request.py) \| [MitigationactionsActionsRequestDict](amazon_iot_device_management/models/mitigationactions_actions_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateMitigationActionResponse](amazon_iot_device_management/models/create_mitigation_action_response.py), [CreateMitigationActionErrorBody](amazon_iot_device_management/errors/create_mitigation_action_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateMitigationActionResponse](amazon_iot_device_management/models/create_mitigation_action_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateMitigationActionErrorBody](amazon_iot_device_management/errors/create_mitigation_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_mitigation_action(action_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteMitigationActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a defined mitigation action from your Amazon Web Services accounts.

Requires permission to access the DeleteMitigationAction action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mitigationactions.with_raw_response.delete_mitigation_action("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMitigationActionErrorBody
```

**Async**

```python
result = await async_client.mitigationactions.with_raw_response.delete_mitigation_action("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMitigationActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>action_name</code> | <code>str</code> | The name of the mitigation action that you want to delete. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteMitigationActionErrorBody](amazon_iot_device_management/errors/delete_mitigation_action_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteMitigationActionErrorBody](amazon_iot_device_management/errors/delete_mitigation_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_mitigation_action(action_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeMitigationActionResponse, DescribeMitigationActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a mitigation action.

Requires permission to access the DescribeMitigationAction action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mitigationactions.with_raw_response.describe_mitigation_action("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeMitigationActionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMitigationActionErrorBody
```

**Async**

```python
result = await async_client.mitigationactions.with_raw_response.describe_mitigation_action("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeMitigationActionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMitigationActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>action_name</code> | <code>str</code> | The friendly name that uniquely identifies the mitigation action. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeMitigationActionResponse](amazon_iot_device_management/models/describe_mitigation_action_response.py), [DescribeMitigationActionErrorBody](amazon_iot_device_management/errors/describe_mitigation_action_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeMitigationActionResponse](amazon_iot_device_management/models/describe_mitigation_action_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeMitigationActionErrorBody](amazon_iot_device_management/errors/describe_mitigation_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_mitigation_actions(*, action_type: MitigationActionTypeOrStr | None = None, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListMitigationActionsResponse, ListMitigationActionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of all mitigation actions that match the specified filter criteria.

Requires permission to access the ListMitigationActions action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mitigationactions.with_raw_response.list_mitigation_actions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMitigationActionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMitigationActionsErrorBody
```

**Async**

```python
result = await async_client.mitigationactions.with_raw_response.list_mitigation_actions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMitigationActionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMitigationActionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>action_type</code> | <code>[MitigationActionTypeOrStr](amazon_iot_device_management/models/enums/mitigation_action_type.py) \| None</code> | Specify a value to limit the result to mitigation actions with a specific action type.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time. The default is 25.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListMitigationActionsResponse](amazon_iot_device_management/models/list_mitigation_actions_response.py), [ListMitigationActionsErrorBody](amazon_iot_device_management/errors/list_mitigation_actions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListMitigationActionsResponse](amazon_iot_device_management/models/list_mitigation_actions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListMitigationActionsErrorBody](amazon_iot_device_management/errors/list_mitigation_actions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_mitigation_action(action_name: str, body: MitigationactionsActionsRequestUpdateMitigationAction | MitigationactionsActionsRequestUpdateMitigationActionDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateMitigationActionResponse, UpdateMitigationActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the definition for the specified mitigation action.

Requires permission to access the UpdateMitigationAction action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mitigationactions.with_raw_response.update_mitigation_action(
    "some example string", MitigationactionsActionsRequestUpdateMitigationAction()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateMitigationActionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMitigationActionErrorBody
```

**Async**

```python
result = await async_client.mitigationactions.with_raw_response.update_mitigation_action(
    "some example string", MitigationactionsActionsRequestUpdateMitigationAction()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateMitigationActionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMitigationActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>action_name</code> | <code>str</code> | The friendly name for the mitigation action. You cannot change the name by using <code>UpdateMitigationAction</code>. Instead, you must delete and recreate the mitigation action with the new name. |
| <code>body</code> | <code>[MitigationactionsActionsRequestUpdateMitigationAction](amazon_iot_device_management/models/mitigationactions_actions_request_update_mitigation_action.py) \| [MitigationactionsActionsRequestUpdateMitigationActionDict](amazon_iot_device_management/models/mitigationactions_actions_request_update_mitigation_action.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[UpdateMitigationActionResponse](amazon_iot_device_management/models/update_mitigation_action_response.py), [UpdateMitigationActionErrorBody](amazon_iot_device_management/errors/update_mitigation_action_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateMitigationActionResponse](amazon_iot_device_management/models/update_mitigation_action_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateMitigationActionErrorBody](amazon_iot_device_management/errors/update_mitigation_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## OtaUpdates

> Source: [OtaUpdates](amazon_iot_device_management/apis/ota_updates.py)

<details>
<summary><code>def create_ota_update(ota_update_id: str, body: OtaUpdatesRequest | OtaUpdatesRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateOtaUpdateResponse, CreateOtaUpdateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an IoT OTA update on a target group of things or groups.

Requires permission to access the CreateOTAUpdate action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ota_updates.with_raw_response.create_ota_update(
    "some example string",
    OtaUpdatesRequest(targets=["some example string"], files=[OtaUpdateFile()], role_arn="some example string"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateOtaUpdateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateOtaUpdateErrorBody
```

**Async**

```python
result = await async_client.ota_updates.with_raw_response.create_ota_update(
    "some example string",
    OtaUpdatesRequest(targets=["some example string"], files=[OtaUpdateFile()], role_arn="some example string"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateOtaUpdateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateOtaUpdateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ota_update_id</code> | <code>str</code> | The ID of the OTA update to be created. |
| <code>body</code> | <code>[OtaUpdatesRequest](amazon_iot_device_management/models/ota_updates_request.py) \| [OtaUpdatesRequestDict](amazon_iot_device_management/models/ota_updates_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateOtaUpdateResponse](amazon_iot_device_management/models/create_ota_update_response.py), [CreateOtaUpdateErrorBody](amazon_iot_device_management/errors/create_ota_update_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateOtaUpdateResponse](amazon_iot_device_management/models/create_ota_update_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateOtaUpdateErrorBody](amazon_iot_device_management/errors/create_ota_update_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486, 487 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_ota_update(ota_update_id: str, *, delete_stream: bool | None = None, force_delete_aws_job: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteOtaUpdateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an OTA update.

Requires permission to access the DeleteOTAUpdate action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ota_updates.with_raw_response.delete_ota_update("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteOtaUpdateErrorBody
```

**Async**

```python
result = await async_client.ota_updates.with_raw_response.delete_ota_update("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteOtaUpdateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ota_update_id</code> | <code>str</code> | The ID of the OTA update to delete. |
| <code>delete_stream</code> | <code>bool \| None</code> | When true, the stream created by the OTAUpdate process is deleted when the OTA update is deleted. Ignored if the stream specified in the OTAUpdate is supplied by the user.<br>**Default**: <code>None</code> |
| <code>force_delete_aws_job</code> | <code>bool \| None</code> | When true, deletes the IoT job created by the OTAUpdate process even if it is "IN_PROGRESS". Otherwise, if the job is not in a terminal state ("COMPLETED" or "CANCELED") an exception will occur. The default is false.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteOtaUpdateErrorBody](amazon_iot_device_management/errors/delete_ota_update_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteOtaUpdateErrorBody](amazon_iot_device_management/errors/delete_ota_update_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ota_update(ota_update_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetOtaUpdateResponse, GetOtaUpdateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets an OTA update.

Requires permission to access the GetOTAUpdate action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ota_updates.with_raw_response.get_ota_update("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetOtaUpdateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOtaUpdateErrorBody
```

**Async**

```python
result = await async_client.ota_updates.with_raw_response.get_ota_update("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetOtaUpdateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOtaUpdateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>ota_update_id</code> | <code>str</code> | The OTA update ID. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[GetOtaUpdateResponse](amazon_iot_device_management/models/get_ota_update_response.py), [GetOtaUpdateErrorBody](amazon_iot_device_management/errors/get_ota_update_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetOtaUpdateResponse](amazon_iot_device_management/models/get_ota_update_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetOtaUpdateErrorBody](amazon_iot_device_management/errors/get_ota_update_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_ota_updates(*, max_results: int | None = None, next_token: str | None = None, ota_update_status: OtaUpdateStatusOrStr | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListOtaUpdatesResponse, ListOtaUpdatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists OTA updates.

Requires permission to access the ListOTAUpdates action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ota_updates.with_raw_response.list_ota_updates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListOtaUpdatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOtaUpdatesErrorBody
```

**Async**

```python
result = await async_client.ota_updates.with_raw_response.list_ota_updates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListOtaUpdatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOtaUpdatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | A token used to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>ota_update_status</code> | <code>[OtaUpdateStatusOrStr](amazon_iot_device_management/models/enums/ota_update_status.py) \| None</code> | The OTA update job status.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListOtaUpdatesResponse](amazon_iot_device_management/models/list_ota_updates_response.py), [ListOtaUpdatesErrorBody](amazon_iot_device_management/errors/list_ota_updates_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListOtaUpdatesResponse](amazon_iot_device_management/models/list_ota_updates_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListOtaUpdatesErrorBody](amazon_iot_device_management/errors/list_ota_updates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Policies

> Source: [Policies](amazon_iot_device_management/apis/policies.py)

<details>
<summary><code>def create_policy(policy_name: str, body: PoliciesRequest | PoliciesRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatePolicyResponse, CreatePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an IoT policy.

The created policy is the default version for the policy. This operation creates a policy version with a version identifier of 1 and sets 1 as the policy's default version.

Requires permission to access the CreatePolicy action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.create_policy(
    "some example string", PoliciesRequest(policy_document="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePolicyErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.create_policy(
    "some example string", PoliciesRequest(policy_document="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>policy_name</code> | <code>str</code> | The policy name. |
| <code>body</code> | <code>[PoliciesRequest](amazon_iot_device_management/models/policies_request.py) \| [PoliciesRequestDict](amazon_iot_device_management/models/policies_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreatePolicyResponse](amazon_iot_device_management/models/create_policy_response.py), [CreatePolicyErrorBody](amazon_iot_device_management/errors/create_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatePolicyResponse](amazon_iot_device_management/models/create_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreatePolicyErrorBody](amazon_iot_device_management/errors/create_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_policy_version(policy_name: str, body: PoliciesVersionRequest | PoliciesVersionRequestDict, *, set_as_default: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatePolicyVersionResponse, CreatePolicyVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new version of the specified IoT policy. To update a policy, create a new policy version. A managed policy can have up to five versions. If the policy has five versions, you must use DeletePolicyVersion to delete an existing version before you create a new one.

Optionally, you can set the new version as the policy's default version. The default version is the operative version (that is, the version that is in effect for the certificates to which the policy is attached).

Requires permission to access the CreatePolicyVersion action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.create_policy_version(
    "some example string", PoliciesVersionRequest(policy_document="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePolicyVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePolicyVersionErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.create_policy_version(
    "some example string", PoliciesVersionRequest(policy_document="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePolicyVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePolicyVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>policy_name</code> | <code>str</code> | The policy name. |
| <code>body</code> | <code>[PoliciesVersionRequest](amazon_iot_device_management/models/policies_version_request.py) \| [PoliciesVersionRequestDict](amazon_iot_device_management/models/policies_version_request.py)</code> | The request body. |
| <code>set_as_default</code> | <code>bool \| None</code> | Specifies whether the policy version is set as the default. When this parameter is true, the new policy version becomes the operative version (that is, the version that is in effect for the certificates to which the policy is attached).<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreatePolicyVersionResponse](amazon_iot_device_management/models/create_policy_version_response.py), [CreatePolicyVersionErrorBody](amazon_iot_device_management/errors/create_policy_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatePolicyVersionResponse](amazon_iot_device_management/models/create_policy_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreatePolicyVersionErrorBody](amazon_iot_device_management/errors/create_policy_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486, 487 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_policy(policy_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeletePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified policy.

A policy cannot be deleted if it has non-default versions or it is attached to any certificate.

To delete a policy, use the DeletePolicyVersion action to delete all non-default versions of the policy; use the DetachPolicy action to detach the policy from any certificate; and then use the DeletePolicy action to delete the policy.

When a policy is deleted using DeletePolicy, its default version is deleted with it.

Because of the distributed nature of Amazon Web Services, it can take up to five minutes after a policy is detached before it's ready to be deleted.

Requires permission to access the DeletePolicy action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.delete_policy("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePolicyErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.delete_policy("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>policy_name</code> | <code>str</code> | The name of the policy to delete. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [DeletePolicyErrorBody](amazon_iot_device_management/errors/delete_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeletePolicyErrorBody](amazon_iot_device_management/errors/delete_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_policy_version(policy_name: str, policy_version_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeletePolicyVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified version of the specified policy. You cannot delete the default version of a policy using this action. To delete the default version of a policy, use DeletePolicy. To find out which version of a policy is marked as the default version, use ListPolicyVersions.

Requires permission to access the DeletePolicyVersion action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.delete_policy_version("some example string", "some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePolicyVersionErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.delete_policy_version(
    "some example string", "some example string"
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePolicyVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>policy_name</code> | <code>str</code> | The name of the policy. |
| <code>policy_version_id</code> | <code>str</code> | The policy version ID. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [DeletePolicyVersionErrorBody](amazon_iot_device_management/errors/delete_policy_version_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeletePolicyVersionErrorBody](amazon_iot_device_management/errors/delete_policy_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_policy(policy_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPolicyResponse, GetPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the specified policy with the policy document of the default version.

Requires permission to access the GetPolicy action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.get_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolicyErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.get_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>policy_name</code> | <code>str</code> | The name of the policy. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[GetPolicyResponse](amazon_iot_device_management/models/get_policy_response.py), [GetPolicyErrorBody](amazon_iot_device_management/errors/get_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPolicyResponse](amazon_iot_device_management/models/get_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPolicyErrorBody](amazon_iot_device_management/errors/get_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_policy_version(policy_name: str, policy_version_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPolicyVersionResponse, GetPolicyVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the specified policy version.

Requires permission to access the GetPolicyVersion action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.get_policy_version("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPolicyVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolicyVersionErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.get_policy_version("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPolicyVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPolicyVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>policy_name</code> | <code>str</code> | The name of the policy. |
| <code>policy_version_id</code> | <code>str</code> | The policy version ID. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[GetPolicyVersionResponse](amazon_iot_device_management/models/get_policy_version_response.py), [GetPolicyVersionErrorBody](amazon_iot_device_management/errors/get_policy_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPolicyVersionResponse](amazon_iot_device_management/models/get_policy_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPolicyVersionErrorBody](amazon_iot_device_management/errors/get_policy_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_policies(*, marker: str | None = None, page_size: int | None = None, is_ascending_order: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPoliciesResponse, ListPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists your policies.

Requires permission to access the ListPolicies action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.list_policies()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPoliciesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPoliciesErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.list_policies()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPoliciesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>marker</code> | <code>str \| None</code> | The marker for the next set of results.<br>**Default**: <code>None</code> |
| <code>page_size</code> | <code>int \| None</code> | The result page size.<br>**Default**: <code>None</code> |
| <code>is_ascending_order</code> | <code>bool \| None</code> | Specifies the order for results. If true, the results are returned in ascending creation order.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListPoliciesResponse](amazon_iot_device_management/models/list_policies_response.py), [ListPoliciesErrorBody](amazon_iot_device_management/errors/list_policies_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPoliciesResponse](amazon_iot_device_management/models/list_policies_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPoliciesErrorBody](amazon_iot_device_management/errors/list_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_policy_versions(policy_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPolicyVersionsResponse, ListPolicyVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the versions of the specified policy and identifies the default version.

Requires permission to access the ListPolicyVersions action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.list_policy_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPolicyVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPolicyVersionsErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.list_policy_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPolicyVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPolicyVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>policy_name</code> | <code>str</code> | The policy name. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListPolicyVersionsResponse](amazon_iot_device_management/models/list_policy_versions_response.py), [ListPolicyVersionsErrorBody](amazon_iot_device_management/errors/list_policy_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPolicyVersionsResponse](amazon_iot_device_management/models/list_policy_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPolicyVersionsErrorBody](amazon_iot_device_management/errors/list_policy_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_default_policy_version(policy_name: str, policy_version_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetDefaultPolicyVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the specified version of the specified policy as the policy's default (operative) version. This action affects all certificates to which the policy is attached. To list the principals the policy is attached to, use the ListPrincipalPolicies action.

Requires permission to access the SetDefaultPolicyVersion action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policies.with_raw_response.set_default_policy_version("some example string", "some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetDefaultPolicyVersionErrorBody
```

**Async**

```python
result = await async_client.policies.with_raw_response.set_default_policy_version(
    "some example string", "some example string"
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetDefaultPolicyVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>policy_name</code> | <code>str</code> | The policy name. |
| <code>policy_version_id</code> | <code>str</code> | The policy version ID. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [SetDefaultPolicyVersionErrorBody](amazon_iot_device_management/errors/set_default_policy_version_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetDefaultPolicyVersionErrorBody](amazon_iot_device_management/errors/set_default_policy_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## PolicyPrincipals

> Source: [PolicyPrincipals](amazon_iot_device_management/apis/policy_principals.py)

<details>
<summary><code>def list_policy_principals(x_amzn_iot_policy: str, *, marker: str | None = None, page_size: int | None = None, is_ascending_order: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPolicyPrincipalsResponse, ListPolicyPrincipalsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the principals associated with the specified policy.

Note: This action is deprecated and works as expected for backward compatibility, but we won't add enhancements. Use ListTargetsForPolicy instead.

Requires permission to access the ListPolicyPrincipals action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy_principals.with_raw_response.list_policy_principals("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPolicyPrincipalsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPolicyPrincipalsErrorBody
```

**Async**

```python
result = await async_client.policy_principals.with_raw_response.list_policy_principals("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPolicyPrincipalsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPolicyPrincipalsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amzn_iot_policy</code> | <code>str</code> | The policy name. |
| <code>marker</code> | <code>str \| None</code> | The marker for the next set of results.<br>**Default**: <code>None</code> |
| <code>page_size</code> | <code>int \| None</code> | The result page size.<br>**Default**: <code>None</code> |
| <code>is_ascending_order</code> | <code>bool \| None</code> | Specifies the order for results. If true, the results are returned in ascending creation order.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListPolicyPrincipalsResponse](amazon_iot_device_management/models/list_policy_principals_response.py), [ListPolicyPrincipalsErrorBody](amazon_iot_device_management/errors/list_policy_principals_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPolicyPrincipalsResponse](amazon_iot_device_management/models/list_policy_principals_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPolicyPrincipalsErrorBody](amazon_iot_device_management/errors/list_policy_principals_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## PolicyTargets

> Source: [PolicyTargets](amazon_iot_device_management/apis/policy_targets.py)

<details>
<summary><code>def list_targets_for_policy(policy_name: str, *, marker: str | None = None, page_size: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTargetsForPolicyResponse, ListTargetsForPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List targets for the specified policy.

Requires permission to access the ListTargetsForPolicy action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy_targets.with_raw_response.list_targets_for_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTargetsForPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTargetsForPolicyErrorBody
```

**Async**

```python
result = await async_client.policy_targets.with_raw_response.list_targets_for_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTargetsForPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTargetsForPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>policy_name</code> | <code>str</code> | The policy name. |
| <code>marker</code> | <code>str \| None</code> | A marker used to get the next set of results.<br>**Default**: <code>None</code> |
| <code>page_size</code> | <code>int \| None</code> | The maximum number of results to return at one time.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListTargetsForPolicyResponse](amazon_iot_device_management/models/list_targets_for_policy_response.py), [ListTargetsForPolicyErrorBody](amazon_iot_device_management/errors/list_targets_for_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTargetsForPolicyResponse](amazon_iot_device_management/models/list_targets_for_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTargetsForPolicyErrorBody](amazon_iot_device_management/errors/list_targets_for_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## PrincipalPolicies

> Source: [PrincipalPolicies](amazon_iot_device_management/apis/principal_policies.py)

<details>
<summary><code>def attach_principal_policy(policy_name: str, x_amzn_iot_principal: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AttachPrincipalPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches the specified policy to the specified principal (certificate or other credential).

Note: This action is deprecated and works as expected for backward compatibility, but we won't add enhancements. Use AttachPolicy instead.

Requires permission to access the AttachPrincipalPolicy action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.principal_policies.with_raw_response.attach_principal_policy(
    "some example string", "some example string"
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachPrincipalPolicyErrorBody
```

**Async**

```python
result = await async_client.principal_policies.with_raw_response.attach_principal_policy(
    "some example string", "some example string"
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachPrincipalPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>policy_name</code> | <code>str</code> | The policy name. |
| <code>x_amzn_iot_principal</code> | <code>str</code> | The principal, which can be a certificate ARN (as returned from the CreateCertificate operation) or an Amazon Cognito ID. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [AttachPrincipalPolicyErrorBody](amazon_iot_device_management/errors/attach_principal_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AttachPrincipalPolicyErrorBody](amazon_iot_device_management/errors/attach_principal_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_principal_policy(policy_name: str, x_amzn_iot_principal: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetachPrincipalPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified policy from the specified certificate.

Note: This action is deprecated and works as expected for backward compatibility, but we won't add enhancements. Use DetachPolicy instead.

Requires permission to access the DetachPrincipalPolicy action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.principal_policies.with_raw_response.detach_principal_policy(
    "some example string", "some example string"
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachPrincipalPolicyErrorBody
```

**Async**

```python
result = await async_client.principal_policies.with_raw_response.detach_principal_policy(
    "some example string", "some example string"
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachPrincipalPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>policy_name</code> | <code>str</code> | The name of the policy to detach. |
| <code>x_amzn_iot_principal</code> | <code>str</code> | <p>The principal.</p> <p>Valid principals are CertificateArn (arn:aws:iot:<i>region</i>:<i>accountId</i>:cert/<i>certificateId</i>), thingGroupArn (arn:aws:iot:<i>region</i>:<i>accountId</i>:thinggroup/<i>groupName</i>) and CognitoId (<i>region</i>:<i>id</i>).</p> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [DetachPrincipalPolicyErrorBody](amazon_iot_device_management/errors/detach_principal_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetachPrincipalPolicyErrorBody](amazon_iot_device_management/errors/detach_principal_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_principal_policies(x_amzn_iot_principal: str, *, marker: str | None = None, page_size: int | None = None, is_ascending_order: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPrincipalPoliciesResponse, ListPrincipalPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the policies attached to the specified principal. If you use an Cognito identity, the ID must be in AmazonCognito Identity format.

Note: This action is deprecated and works as expected for backward compatibility, but we won't add enhancements. Use ListAttachedPolicies instead.

Requires permission to access the ListPrincipalPolicies action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.principal_policies.with_raw_response.list_principal_policies("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPrincipalPoliciesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPrincipalPoliciesErrorBody
```

**Async**

```python
result = await async_client.principal_policies.with_raw_response.list_principal_policies("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPrincipalPoliciesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPrincipalPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amzn_iot_principal</code> | <code>str</code> | The principal. Valid principals are CertificateArn (arn:aws:iot:<i>region</i>:<i>accountId</i>:cert/<i>certificateId</i>), thingGroupArn (arn:aws:iot:<i>region</i>:<i>accountId</i>:thinggroup/<i>groupName</i>) and CognitoId (<i>region</i>:<i>id</i>). |
| <code>marker</code> | <code>str \| None</code> | The marker for the next set of results.<br>**Default**: <code>None</code> |
| <code>page_size</code> | <code>int \| None</code> | The result page size.<br>**Default**: <code>None</code> |
| <code>is_ascending_order</code> | <code>bool \| None</code> | Specifies the order for results. If true, results are returned in ascending creation order.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListPrincipalPoliciesResponse](amazon_iot_device_management/models/list_principal_policies_response.py), [ListPrincipalPoliciesErrorBody](amazon_iot_device_management/errors/list_principal_policies_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPrincipalPoliciesResponse](amazon_iot_device_management/models/list_principal_policies_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPrincipalPoliciesErrorBody](amazon_iot_device_management/errors/list_principal_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Principals

> Source: [Principals](amazon_iot_device_management/apis/principals.py)

<details>
<summary><code>def list_principal_things(x_amzn_principal: str, *, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPrincipalThingsResponse, ListPrincipalThingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the things associated with the specified principal. A principal can be X.509 certificates, IAM users, groups, and roles, Amazon Cognito identities or federated identities.

Requires permission to access the ListPrincipalThings action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.principals.with_raw_response.list_principal_things("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPrincipalThingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPrincipalThingsErrorBody
```

**Async**

```python
result = await async_client.principals.with_raw_response.list_principal_things("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPrincipalThingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPrincipalThingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amzn_principal</code> | <code>str</code> | The principal. |
| <code>next_token</code> | <code>str \| None</code> | To retrieve the next set of results, the <code>nextToken</code> value from a previous response; otherwise <b>null</b> to receive the first set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in this operation.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListPrincipalThingsResponse](amazon_iot_device_management/models/list_principal_things_response.py), [ListPrincipalThingsErrorBody](amazon_iot_device_management/errors/list_principal_things_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPrincipalThingsResponse](amazon_iot_device_management/models/list_principal_things_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPrincipalThingsErrorBody](amazon_iot_device_management/errors/list_principal_things_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ProvisioningTemplates

> Source: [ProvisioningTemplates](amazon_iot_device_management/apis/provisioning_templates.py)

<details>
<summary><code>def create_provisioning_claim(template_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateProvisioningClaimResponse, CreateProvisioningClaimErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a provisioning claim.

Requires permission to access the CreateProvisioningClaim action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.provisioning_templates.with_raw_response.create_provisioning_claim("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateProvisioningClaimResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProvisioningClaimErrorBody
```

**Async**

```python
result = await async_client.provisioning_templates.with_raw_response.create_provisioning_claim("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateProvisioningClaimResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProvisioningClaimErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>template_name</code> | <code>str</code> | The name of the provisioning template to use. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateProvisioningClaimResponse](amazon_iot_device_management/models/create_provisioning_claim_response.py), [CreateProvisioningClaimErrorBody](amazon_iot_device_management/errors/create_provisioning_claim_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateProvisioningClaimResponse](amazon_iot_device_management/models/create_provisioning_claim_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateProvisioningClaimErrorBody](amazon_iot_device_management/errors/create_provisioning_claim_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_provisioning_template(body: ProvisioningTemplatesRequest | ProvisioningTemplatesRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateProvisioningTemplateResponse, CreateProvisioningTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a provisioning template.

Requires permission to access the CreateProvisioningTemplate action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.provisioning_templates.with_raw_response.create_provisioning_template(
    ProvisioningTemplatesRequest(
        template_name="some example string",
        template_body="some example string",
        provisioning_role_arn="some example string",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateProvisioningTemplateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProvisioningTemplateErrorBody
```

**Async**

```python
result = await async_client.provisioning_templates.with_raw_response.create_provisioning_template(
    ProvisioningTemplatesRequest(
        template_name="some example string",
        template_body="some example string",
        provisioning_role_arn="some example string",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateProvisioningTemplateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProvisioningTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ProvisioningTemplatesRequest](amazon_iot_device_management/models/provisioning_templates_request.py) \| [ProvisioningTemplatesRequestDict](amazon_iot_device_management/models/provisioning_templates_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateProvisioningTemplateResponse](amazon_iot_device_management/models/create_provisioning_template_response.py), [CreateProvisioningTemplateErrorBody](amazon_iot_device_management/errors/create_provisioning_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateProvisioningTemplateResponse](amazon_iot_device_management/models/create_provisioning_template_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateProvisioningTemplateErrorBody](amazon_iot_device_management/errors/create_provisioning_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_provisioning_template_version(template_name: str, body: ProvisioningTemplatesVersionsRequest | ProvisioningTemplatesVersionsRequestDict, *, set_as_default: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateProvisioningTemplateVersionResponse, CreateProvisioningTemplateVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new version of a provisioning template.

Requires permission to access the CreateProvisioningTemplateVersion action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.provisioning_templates.with_raw_response.create_provisioning_template_version(
    "some example string", ProvisioningTemplatesVersionsRequest(template_body="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateProvisioningTemplateVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProvisioningTemplateVersionErrorBody
```

**Async**

```python
result = await async_client.provisioning_templates.with_raw_response.create_provisioning_template_version(
    "some example string", ProvisioningTemplatesVersionsRequest(template_body="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateProvisioningTemplateVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProvisioningTemplateVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>template_name</code> | <code>str</code> | The name of the provisioning template. |
| <code>body</code> | <code>[ProvisioningTemplatesVersionsRequest](amazon_iot_device_management/models/provisioning_templates_versions_request.py) \| [ProvisioningTemplatesVersionsRequestDict](amazon_iot_device_management/models/provisioning_templates_versions_request.py)</code> | The request body. |
| <code>set_as_default</code> | <code>bool \| None</code> | Sets a fleet provision template version as the default version.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateProvisioningTemplateVersionResponse](amazon_iot_device_management/models/create_provisioning_template_version_response.py), [CreateProvisioningTemplateVersionErrorBody](amazon_iot_device_management/errors/create_provisioning_template_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateProvisioningTemplateVersionResponse](amazon_iot_device_management/models/create_provisioning_template_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateProvisioningTemplateVersionErrorBody](amazon_iot_device_management/errors/create_provisioning_template_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_provisioning_template(template_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteProvisioningTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a provisioning template.

Requires permission to access the DeleteProvisioningTemplate action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.provisioning_templates.with_raw_response.delete_provisioning_template("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProvisioningTemplateErrorBody
```

**Async**

```python
result = await async_client.provisioning_templates.with_raw_response.delete_provisioning_template("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProvisioningTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>template_name</code> | <code>str</code> | The name of the fleet provision template to delete. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteProvisioningTemplateErrorBody](amazon_iot_device_management/errors/delete_provisioning_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteProvisioningTemplateErrorBody](amazon_iot_device_management/errors/delete_provisioning_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_provisioning_template_version(template_name: str, version_id: int, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteProvisioningTemplateVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a provisioning template version.

Requires permission to access the DeleteProvisioningTemplateVersion action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.provisioning_templates.with_raw_response.delete_provisioning_template_version("some example string", 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProvisioningTemplateVersionErrorBody
```

**Async**

```python
result = await async_client.provisioning_templates.with_raw_response.delete_provisioning_template_version(
    "some example string", 1
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProvisioningTemplateVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>template_name</code> | <code>str</code> | The name of the provisioning template version to delete. |
| <code>version_id</code> | <code>int</code> | The provisioning template version ID to delete. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteProvisioningTemplateVersionErrorBody](amazon_iot_device_management/errors/delete_provisioning_template_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteProvisioningTemplateVersionErrorBody](amazon_iot_device_management/errors/delete_provisioning_template_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_provisioning_template(template_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeProvisioningTemplateResponse, DescribeProvisioningTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a provisioning template.

Requires permission to access the DescribeProvisioningTemplate action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.provisioning_templates.with_raw_response.describe_provisioning_template("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeProvisioningTemplateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeProvisioningTemplateErrorBody
```

**Async**

```python
result = await async_client.provisioning_templates.with_raw_response.describe_provisioning_template(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeProvisioningTemplateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeProvisioningTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>template_name</code> | <code>str</code> | The name of the provisioning template. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeProvisioningTemplateResponse](amazon_iot_device_management/models/describe_provisioning_template_response.py), [DescribeProvisioningTemplateErrorBody](amazon_iot_device_management/errors/describe_provisioning_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeProvisioningTemplateResponse](amazon_iot_device_management/models/describe_provisioning_template_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeProvisioningTemplateErrorBody](amazon_iot_device_management/errors/describe_provisioning_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_provisioning_template_version(template_name: str, version_id: int, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeProvisioningTemplateVersionResponse, DescribeProvisioningTemplateVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a provisioning template version.

Requires permission to access the DescribeProvisioningTemplateVersion action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.provisioning_templates.with_raw_response.describe_provisioning_template_version(
    "some example string", 1
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeProvisioningTemplateVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeProvisioningTemplateVersionErrorBody
```

**Async**

```python
result = await async_client.provisioning_templates.with_raw_response.describe_provisioning_template_version(
    "some example string", 1
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeProvisioningTemplateVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeProvisioningTemplateVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>template_name</code> | <code>str</code> | The template name. |
| <code>version_id</code> | <code>int</code> | The provisioning template version ID. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeProvisioningTemplateVersionResponse](amazon_iot_device_management/models/describe_provisioning_template_version_response.py), [DescribeProvisioningTemplateVersionErrorBody](amazon_iot_device_management/errors/describe_provisioning_template_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeProvisioningTemplateVersionResponse](amazon_iot_device_management/models/describe_provisioning_template_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeProvisioningTemplateVersionErrorBody](amazon_iot_device_management/errors/describe_provisioning_template_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_provisioning_template_versions(template_name: str, *, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListProvisioningTemplateVersionsResponse, ListProvisioningTemplateVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A list of provisioning template versions.

Requires permission to access the ListProvisioningTemplateVersions action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.provisioning_templates.with_raw_response.list_provisioning_template_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProvisioningTemplateVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProvisioningTemplateVersionsErrorBody
```

**Async**

```python
result = await async_client.provisioning_templates.with_raw_response.list_provisioning_template_versions(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProvisioningTemplateVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProvisioningTemplateVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>template_name</code> | <code>str</code> | The name of the provisioning template. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | A token to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListProvisioningTemplateVersionsResponse](amazon_iot_device_management/models/list_provisioning_template_versions_response.py), [ListProvisioningTemplateVersionsErrorBody](amazon_iot_device_management/errors/list_provisioning_template_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListProvisioningTemplateVersionsResponse](amazon_iot_device_management/models/list_provisioning_template_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListProvisioningTemplateVersionsErrorBody](amazon_iot_device_management/errors/list_provisioning_template_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_provisioning_templates(*, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListProvisioningTemplatesResponse, ListProvisioningTemplatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the provisioning templates in your Amazon Web Services account.

Requires permission to access the ListProvisioningTemplates action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.provisioning_templates.with_raw_response.list_provisioning_templates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProvisioningTemplatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProvisioningTemplatesErrorBody
```

**Async**

```python
result = await async_client.provisioning_templates.with_raw_response.list_provisioning_templates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProvisioningTemplatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProvisioningTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | A token to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListProvisioningTemplatesResponse](amazon_iot_device_management/models/list_provisioning_templates_response.py), [ListProvisioningTemplatesErrorBody](amazon_iot_device_management/errors/list_provisioning_templates_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListProvisioningTemplatesResponse](amazon_iot_device_management/models/list_provisioning_templates_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListProvisioningTemplatesErrorBody](amazon_iot_device_management/errors/list_provisioning_templates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_provisioning_template(template_name: str, body: ProvisioningTemplatesRequestUpdateProvisioningTemplate | ProvisioningTemplatesRequestUpdateProvisioningTemplateDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateProvisioningTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a provisioning template.

Requires permission to access the UpdateProvisioningTemplate action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.provisioning_templates.with_raw_response.update_provisioning_template(
    "some example string", ProvisioningTemplatesRequestUpdateProvisioningTemplate()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProvisioningTemplateErrorBody
```

**Async**

```python
result = await async_client.provisioning_templates.with_raw_response.update_provisioning_template(
    "some example string", ProvisioningTemplatesRequestUpdateProvisioningTemplate()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProvisioningTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>template_name</code> | <code>str</code> | The name of the provisioning template. |
| <code>body</code> | <code>[ProvisioningTemplatesRequestUpdateProvisioningTemplate](amazon_iot_device_management/models/provisioning_templates_request_update_provisioning_template.py) \| [ProvisioningTemplatesRequestUpdateProvisioningTemplateDict](amazon_iot_device_management/models/provisioning_templates_request_update_provisioning_template.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateProvisioningTemplateErrorBody](amazon_iot_device_management/errors/update_provisioning_template_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateProvisioningTemplateErrorBody](amazon_iot_device_management/errors/update_provisioning_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Registrationcode

> Source: [Registrationcode](amazon_iot_device_management/apis/registrationcode.py)

<details>
<summary><code>def delete_registration_code(*, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteRegistrationCodeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a CA certificate registration code.

Requires permission to access the DeleteRegistrationCode action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.registrationcode.with_raw_response.delete_registration_code()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRegistrationCodeErrorBody
```

**Async**

```python
result = await async_client.registrationcode.with_raw_response.delete_registration_code()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRegistrationCodeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteRegistrationCodeErrorBody](amazon_iot_device_management/errors/delete_registration_code_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRegistrationCodeErrorBody](amazon_iot_device_management/errors/delete_registration_code_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_registration_code(*, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRegistrationCodeResponse, GetRegistrationCodeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a registration code used to register a CA certificate with IoT.

Requires permission to access the GetRegistrationCode action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.registrationcode.with_raw_response.get_registration_code()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRegistrationCodeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRegistrationCodeErrorBody
```

**Async**

```python
result = await async_client.registrationcode.with_raw_response.get_registration_code()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRegistrationCodeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRegistrationCodeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[GetRegistrationCodeResponse](amazon_iot_device_management/models/get_registration_code_response.py), [GetRegistrationCodeErrorBody](amazon_iot_device_management/errors/get_registration_code_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRegistrationCodeResponse](amazon_iot_device_management/models/get_registration_code_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRegistrationCodeErrorBody](amazon_iot_device_management/errors/get_registration_code_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RejectCertificateTransfer

> Source: [RejectCertificateTransfer](amazon_iot_device_management/apis/reject_certificate_transfer.py)

<details>
<summary><code>def reject_certificate_transfer(certificate_id: str, body: RejectCertificateTransferRequest | RejectCertificateTransferRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RejectCertificateTransferErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Rejects a pending certificate transfer. After IoT rejects a certificate transfer, the certificate status changes from PENDING_TRANSFER to INACTIVE.

To check for pending certificate transfers, call ListCertificates to enumerate your certificates.

This operation can only be called by the transfer destination. After it is called, the certificate will be returned to the source's account in the INACTIVE state.

Requires permission to access the RejectCertificateTransfer action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reject_certificate_transfer.with_raw_response.reject_certificate_transfer(
    "some example string", RejectCertificateTransferRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectCertificateTransferErrorBody
```

**Async**

```python
result = await async_client.reject_certificate_transfer.with_raw_response.reject_certificate_transfer(
    "some example string", RejectCertificateTransferRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectCertificateTransferErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>certificate_id</code> | <code>str</code> | The ID of the certificate. (The last part of the certificate ARN contains the certificate ID.) |
| <code>body</code> | <code>[RejectCertificateTransferRequest](amazon_iot_device_management/models/reject_certificate_transfer_request.py) \| [RejectCertificateTransferRequestDict](amazon_iot_device_management/models/reject_certificate_transfer_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [RejectCertificateTransferErrorBody](amazon_iot_device_management/errors/reject_certificate_transfer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RejectCertificateTransferErrorBody](amazon_iot_device_management/errors/reject_certificate_transfer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RoleAliases

> Source: [RoleAliases](amazon_iot_device_management/apis/role_aliases.py)

<details>
<summary><code>def create_role_alias(role_alias: str, body: RoleAliasesRequest | RoleAliasesRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateRoleAliasResponse, CreateRoleAliasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a role alias.

Requires permission to access the CreateRoleAlias action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.role_aliases.with_raw_response.create_role_alias(
    "some example string", RoleAliasesRequest(role_arn="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRoleAliasResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRoleAliasErrorBody
```

**Async**

```python
result = await async_client.role_aliases.with_raw_response.create_role_alias(
    "some example string", RoleAliasesRequest(role_arn="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRoleAliasResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRoleAliasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>role_alias</code> | <code>str</code> | The role alias that points to a role ARN. This allows you to change the role without having to update the device. |
| <code>body</code> | <code>[RoleAliasesRequest](amazon_iot_device_management/models/role_aliases_request.py) \| [RoleAliasesRequestDict](amazon_iot_device_management/models/role_aliases_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateRoleAliasResponse](amazon_iot_device_management/models/create_role_alias_response.py), [CreateRoleAliasErrorBody](amazon_iot_device_management/errors/create_role_alias_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateRoleAliasResponse](amazon_iot_device_management/models/create_role_alias_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateRoleAliasErrorBody](amazon_iot_device_management/errors/create_role_alias_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_role_alias(role_alias: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteRoleAliasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a role alias

Requires permission to access the DeleteRoleAlias action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.role_aliases.with_raw_response.delete_role_alias("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRoleAliasErrorBody
```

**Async**

```python
result = await async_client.role_aliases.with_raw_response.delete_role_alias("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRoleAliasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>role_alias</code> | <code>str</code> | The role alias to delete. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteRoleAliasErrorBody](amazon_iot_device_management/errors/delete_role_alias_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRoleAliasErrorBody](amazon_iot_device_management/errors/delete_role_alias_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_role_alias(role_alias: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeRoleAliasResponse, DescribeRoleAliasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a role alias.

Requires permission to access the DescribeRoleAlias action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.role_aliases.with_raw_response.describe_role_alias("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeRoleAliasResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRoleAliasErrorBody
```

**Async**

```python
result = await async_client.role_aliases.with_raw_response.describe_role_alias("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeRoleAliasResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRoleAliasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>role_alias</code> | <code>str</code> | The role alias to describe. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeRoleAliasResponse](amazon_iot_device_management/models/describe_role_alias_response.py), [DescribeRoleAliasErrorBody](amazon_iot_device_management/errors/describe_role_alias_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeRoleAliasResponse](amazon_iot_device_management/models/describe_role_alias_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeRoleAliasErrorBody](amazon_iot_device_management/errors/describe_role_alias_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_role_aliases(*, page_size: int | None = None, marker: str | None = None, is_ascending_order: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListRoleAliasesResponse, ListRoleAliasesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the role aliases registered in your account.

Requires permission to access the ListRoleAliases action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.role_aliases.with_raw_response.list_role_aliases()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRoleAliasesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRoleAliasesErrorBody
```

**Async**

```python
result = await async_client.role_aliases.with_raw_response.list_role_aliases()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRoleAliasesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRoleAliasesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>page_size</code> | <code>int \| None</code> | The maximum number of results to return at one time.<br>**Default**: <code>None</code> |
| <code>marker</code> | <code>str \| None</code> | A marker used to get the next set of results.<br>**Default**: <code>None</code> |
| <code>is_ascending_order</code> | <code>bool \| None</code> | Return the list of role aliases in ascending alphabetical order.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListRoleAliasesResponse](amazon_iot_device_management/models/list_role_aliases_response.py), [ListRoleAliasesErrorBody](amazon_iot_device_management/errors/list_role_aliases_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListRoleAliasesResponse](amazon_iot_device_management/models/list_role_aliases_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListRoleAliasesErrorBody](amazon_iot_device_management/errors/list_role_aliases_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_role_alias(role_alias: str, body: RoleAliasesRequestUpdateRoleAlias | RoleAliasesRequestUpdateRoleAliasDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateRoleAliasResponse, UpdateRoleAliasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a role alias.

Requires permission to access the UpdateRoleAlias action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.role_aliases.with_raw_response.update_role_alias(
    "some example string", RoleAliasesRequestUpdateRoleAlias()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateRoleAliasResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRoleAliasErrorBody
```

**Async**

```python
result = await async_client.role_aliases.with_raw_response.update_role_alias(
    "some example string", RoleAliasesRequestUpdateRoleAlias()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateRoleAliasResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRoleAliasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>role_alias</code> | <code>str</code> | The role alias to update. |
| <code>body</code> | <code>[RoleAliasesRequestUpdateRoleAlias](amazon_iot_device_management/models/role_aliases_request_update_role_alias.py) \| [RoleAliasesRequestUpdateRoleAliasDict](amazon_iot_device_management/models/role_aliases_request_update_role_alias.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[UpdateRoleAliasResponse](amazon_iot_device_management/models/update_role_alias_response.py), [UpdateRoleAliasErrorBody](amazon_iot_device_management/errors/update_role_alias_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateRoleAliasResponse](amazon_iot_device_management/models/update_role_alias_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateRoleAliasErrorBody](amazon_iot_device_management/errors/update_role_alias_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Rules

> Source: [Rules](amazon_iot_device_management/apis/rules.py)

<details>
<summary><code>def create_topic_rule(rule_name: str, body: RulesRequest | RulesRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, x_amz_tagging: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateTopicRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a rule. Creating rules is an administrator-level action. Any user who has permission to create rules will be able to access data processed by the rule.

Requires permission to access the CreateTopicRule action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.create_topic_rule(
    "some example string", RulesRequest(topic_rule_payload=TopicRulePayload())
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTopicRuleErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.create_topic_rule(
    "some example string", RulesRequest(topic_rule_payload=TopicRulePayload())
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTopicRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rule_name</code> | <code>str</code> | The name of the rule. |
| <code>body</code> | <code>[RulesRequest](amazon_iot_device_management/models/rules_request.py) \| [RulesRequestDict](amazon_iot_device_management/models/rules_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_tagging</code> | <code>str \| None</code> | <p>Metadata which can be used to manage the topic rule.</p> <note> <p>For URI Request parameters use format: ...key1=value1&amp;key2=value2...</p> <p>For the CLI command-line parameter use format: --tags "key1=value1&amp;key2=value2..."</p> <p>For the cli-input-json file use format: "tags": "key1=value1&amp;key2=value2..."</p> </note><br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [CreateTopicRuleErrorBody](amazon_iot_device_management/errors/create_topic_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateTopicRuleErrorBody](amazon_iot_device_management/errors/create_topic_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_topic_rule(rule_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteTopicRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the rule.

Requires permission to access the DeleteTopicRule action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.delete_topic_rule("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTopicRuleErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.delete_topic_rule("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTopicRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rule_name</code> | <code>str</code> | The name of the rule. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [DeleteTopicRuleErrorBody](amazon_iot_device_management/errors/delete_topic_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteTopicRuleErrorBody](amazon_iot_device_management/errors/delete_topic_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_topic_rule(rule_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisableTopicRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables the rule.

Requires permission to access the DisableTopicRule action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.disable_topic_rule("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableTopicRuleErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.disable_topic_rule("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableTopicRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rule_name</code> | <code>str</code> | The name of the rule to disable. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [DisableTopicRuleErrorBody](amazon_iot_device_management/errors/disable_topic_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisableTopicRuleErrorBody](amazon_iot_device_management/errors/disable_topic_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_topic_rule(rule_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EnableTopicRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables the rule.

Requires permission to access the EnableTopicRule action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.enable_topic_rule("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableTopicRuleErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.enable_topic_rule("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableTopicRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rule_name</code> | <code>str</code> | The name of the topic rule to enable. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [EnableTopicRuleErrorBody](amazon_iot_device_management/errors/enable_topic_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EnableTopicRuleErrorBody](amazon_iot_device_management/errors/enable_topic_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_topic_rule(rule_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetTopicRuleResponse, GetTopicRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the rule.

Requires permission to access the GetTopicRule action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.get_topic_rule("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTopicRuleResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTopicRuleErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.get_topic_rule("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTopicRuleResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTopicRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rule_name</code> | <code>str</code> | The name of the rule. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[GetTopicRuleResponse](amazon_iot_device_management/models/get_topic_rule_response.py), [GetTopicRuleErrorBody](amazon_iot_device_management/errors/get_topic_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetTopicRuleResponse](amazon_iot_device_management/models/get_topic_rule_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetTopicRuleErrorBody](amazon_iot_device_management/errors/get_topic_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_topic_rules(*, topic: str | None = None, max_results: int | None = None, next_token: str | None = None, rule_disabled: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTopicRulesResponse, ListTopicRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the rules for the specific topic.

Requires permission to access the ListTopicRules action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.list_topic_rules()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTopicRulesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTopicRulesErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.list_topic_rules()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTopicRulesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTopicRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>topic</code> | <code>str \| None</code> | The topic.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | To retrieve the next set of results, the <code>nextToken</code> value from a previous response; otherwise <b>null</b> to receive the first set of results.<br>**Default**: <code>None</code> |
| <code>rule_disabled</code> | <code>bool \| None</code> | Specifies whether the rule is disabled.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListTopicRulesResponse](amazon_iot_device_management/models/list_topic_rules_response.py), [ListTopicRulesErrorBody](amazon_iot_device_management/errors/list_topic_rules_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTopicRulesResponse](amazon_iot_device_management/models/list_topic_rules_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTopicRulesErrorBody](amazon_iot_device_management/errors/list_topic_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def replace_topic_rule(rule_name: str, body: RulesRequest | RulesRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ReplaceTopicRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Replaces the rule. You must specify all parameters for the new rule. Creating rules is an administrator-level action. Any user who has permission to create rules will be able to access data processed by the rule.

Requires permission to access the ReplaceTopicRule action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.replace_topic_rule(
    "some example string", RulesRequest(topic_rule_payload=TopicRulePayload())
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReplaceTopicRuleErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.replace_topic_rule(
    "some example string", RulesRequest(topic_rule_payload=TopicRulePayload())
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReplaceTopicRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rule_name</code> | <code>str</code> | The name of the rule. |
| <code>body</code> | <code>[RulesRequest](amazon_iot_device_management/models/rules_request.py) \| [RulesRequestDict](amazon_iot_device_management/models/rules_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [ReplaceTopicRuleErrorBody](amazon_iot_device_management/errors/replace_topic_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ReplaceTopicRuleErrorBody](amazon_iot_device_management/errors/replace_topic_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SecurityProfileBehaviors

> Source: [SecurityProfileBehaviors](amazon_iot_device_management/apis/security_profile_behaviors.py)

<details>
<summary><code>def validate_security_profile_behaviors(body: SecurityProfileBehaviorsValidateRequest | SecurityProfileBehaviorsValidateRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ValidateSecurityProfileBehaviorsResponse, ValidateSecurityProfileBehaviorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Validates a Device Defender security profile behaviors specification.

Requires permission to access the ValidateSecurityProfileBehaviors action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.security_profile_behaviors.with_raw_response.validate_security_profile_behaviors(
    SecurityProfileBehaviorsValidateRequest(behaviors=[Behavior(name="some example string")])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ValidateSecurityProfileBehaviorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ValidateSecurityProfileBehaviorsErrorBody
```

**Async**

```python
result = await async_client.security_profile_behaviors.with_raw_response.validate_security_profile_behaviors(
    SecurityProfileBehaviorsValidateRequest(behaviors=[Behavior(name="some example string")])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ValidateSecurityProfileBehaviorsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ValidateSecurityProfileBehaviorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SecurityProfileBehaviorsValidateRequest](amazon_iot_device_management/models/security_profile_behaviors_validate_request.py) \| [SecurityProfileBehaviorsValidateRequestDict](amazon_iot_device_management/models/security_profile_behaviors_validate_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ValidateSecurityProfileBehaviorsResponse](amazon_iot_device_management/models/validate_security_profile_behaviors_response.py), [ValidateSecurityProfileBehaviorsErrorBody](amazon_iot_device_management/errors/validate_security_profile_behaviors_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ValidateSecurityProfileBehaviorsResponse](amazon_iot_device_management/models/validate_security_profile_behaviors_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ValidateSecurityProfileBehaviorsErrorBody](amazon_iot_device_management/errors/validate_security_profile_behaviors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SecurityProfiles

> Source: [SecurityProfiles](amazon_iot_device_management/apis/security_profiles.py)

<details>
<summary><code>def attach_security_profile(security_profile_name: str, security_profile_target_arn: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], AttachSecurityProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a Device Defender security profile with a thing group or this account. Each thing group or account can have up to five security profiles associated with it.

Requires permission to access the AttachSecurityProfile action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.security_profiles.with_raw_response.attach_security_profile(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachSecurityProfileErrorBody
```

**Async**

```python
result = await async_client.security_profiles.with_raw_response.attach_security_profile(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachSecurityProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>security_profile_name</code> | <code>str</code> | The security profile that is attached. |
| <code>security_profile_target_arn</code> | <code>str</code> | The ARN of the target (thing group) to which the security profile is attached. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [AttachSecurityProfileErrorBody](amazon_iot_device_management/errors/attach_security_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[AttachSecurityProfileErrorBody](amazon_iot_device_management/errors/attach_security_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_security_profile(security_profile_name: str, body: SecurityProfilesRequest | SecurityProfilesRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateSecurityProfileResponse, CreateSecurityProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Device Defender security profile.

Requires permission to access the CreateSecurityProfile action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.security_profiles.with_raw_response.create_security_profile(
    "some example string", SecurityProfilesRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSecurityProfileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSecurityProfileErrorBody
```

**Async**

```python
result = await async_client.security_profiles.with_raw_response.create_security_profile(
    "some example string", SecurityProfilesRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSecurityProfileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSecurityProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>security_profile_name</code> | <code>str</code> | The name you are giving to the security profile. |
| <code>body</code> | <code>[SecurityProfilesRequest](amazon_iot_device_management/models/security_profiles_request.py) \| [SecurityProfilesRequestDict](amazon_iot_device_management/models/security_profiles_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateSecurityProfileResponse](amazon_iot_device_management/models/create_security_profile_response.py), [CreateSecurityProfileErrorBody](amazon_iot_device_management/errors/create_security_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateSecurityProfileResponse](amazon_iot_device_management/models/create_security_profile_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateSecurityProfileErrorBody](amazon_iot_device_management/errors/create_security_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_security_profile(security_profile_name: str, *, expected_version: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteSecurityProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Device Defender security profile.

Requires permission to access the DeleteSecurityProfile action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.security_profiles.with_raw_response.delete_security_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSecurityProfileErrorBody
```

**Async**

```python
result = await async_client.security_profiles.with_raw_response.delete_security_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSecurityProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>security_profile_name</code> | <code>str</code> | The name of the security profile to be deleted. |
| <code>expected_version</code> | <code>int \| None</code> | The expected version of the security profile. A new version is generated whenever the security profile is updated. If you specify a value that is different from the actual version, a <code>VersionConflictException</code> is thrown.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteSecurityProfileErrorBody](amazon_iot_device_management/errors/delete_security_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteSecurityProfileErrorBody](amazon_iot_device_management/errors/delete_security_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_security_profile(security_profile_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeSecurityProfileResponse, DescribeSecurityProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a Device Defender security profile.

Requires permission to access the DescribeSecurityProfile action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.security_profiles.with_raw_response.describe_security_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeSecurityProfileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSecurityProfileErrorBody
```

**Async**

```python
result = await async_client.security_profiles.with_raw_response.describe_security_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeSecurityProfileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSecurityProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>security_profile_name</code> | <code>str</code> | The name of the security profile whose information you want to get. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeSecurityProfileResponse](amazon_iot_device_management/models/describe_security_profile_response.py), [DescribeSecurityProfileErrorBody](amazon_iot_device_management/errors/describe_security_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeSecurityProfileResponse](amazon_iot_device_management/models/describe_security_profile_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeSecurityProfileErrorBody](amazon_iot_device_management/errors/describe_security_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_security_profile(security_profile_name: str, security_profile_target_arn: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DetachSecurityProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates a Device Defender security profile from a thing group or from this account.

Requires permission to access the DetachSecurityProfile action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.security_profiles.with_raw_response.detach_security_profile(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachSecurityProfileErrorBody
```

**Async**

```python
result = await async_client.security_profiles.with_raw_response.detach_security_profile(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachSecurityProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>security_profile_name</code> | <code>str</code> | The security profile that is detached. |
| <code>security_profile_target_arn</code> | <code>str</code> | The ARN of the thing group from which the security profile is detached. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DetachSecurityProfileErrorBody](amazon_iot_device_management/errors/detach_security_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DetachSecurityProfileErrorBody](amazon_iot_device_management/errors/detach_security_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_security_profiles(*, next_token: str | None = None, max_results: int | None = None, dimension_name: str | None = None, metric_name: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSecurityProfilesResponse, ListSecurityProfilesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the Device Defender security profiles you've created. You can filter security profiles by dimension or custom metric.

Requires permission to access the ListSecurityProfiles action.

dimensionName and metricName cannot be used in the same request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.security_profiles.with_raw_response.list_security_profiles()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSecurityProfilesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSecurityProfilesErrorBody
```

**Async**

```python
result = await async_client.security_profiles.with_raw_response.list_security_profiles()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSecurityProfilesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSecurityProfilesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time.<br>**Default**: <code>None</code> |
| <code>dimension_name</code> | <code>str \| None</code> | A filter to limit results to the security profiles that use the defined dimension. Cannot be used with <code>metricName</code><br>**Default**: <code>None</code> |
| <code>metric_name</code> | <code>str \| None</code> | The name of the custom metric. Cannot be used with <code>dimensionName</code>.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListSecurityProfilesResponse](amazon_iot_device_management/models/list_security_profiles_response.py), [ListSecurityProfilesErrorBody](amazon_iot_device_management/errors/list_security_profiles_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSecurityProfilesResponse](amazon_iot_device_management/models/list_security_profiles_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListSecurityProfilesErrorBody](amazon_iot_device_management/errors/list_security_profiles_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_targets_for_security_profile(security_profile_name: str, *, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTargetsForSecurityProfileResponse, ListTargetsForSecurityProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the targets (thing groups) associated with a given Device Defender security profile.

Requires permission to access the ListTargetsForSecurityProfile action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.security_profiles.with_raw_response.list_targets_for_security_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTargetsForSecurityProfileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTargetsForSecurityProfileErrorBody
```

**Async**

```python
result = await async_client.security_profiles.with_raw_response.list_targets_for_security_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTargetsForSecurityProfileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTargetsForSecurityProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>security_profile_name</code> | <code>str</code> | The security profile. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListTargetsForSecurityProfileResponse](amazon_iot_device_management/models/list_targets_for_security_profile_response.py), [ListTargetsForSecurityProfileErrorBody](amazon_iot_device_management/errors/list_targets_for_security_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTargetsForSecurityProfileResponse](amazon_iot_device_management/models/list_targets_for_security_profile_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTargetsForSecurityProfileErrorBody](amazon_iot_device_management/errors/list_targets_for_security_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_security_profile(security_profile_name: str, body: SecurityProfilesRequestUpdateSecurityProfile | SecurityProfilesRequestUpdateSecurityProfileDict, *, expected_version: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateSecurityProfileResponse, UpdateSecurityProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a Device Defender security profile.

Requires permission to access the UpdateSecurityProfile action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.security_profiles.with_raw_response.update_security_profile(
    "some example string", SecurityProfilesRequestUpdateSecurityProfile()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateSecurityProfileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSecurityProfileErrorBody
```

**Async**

```python
result = await async_client.security_profiles.with_raw_response.update_security_profile(
    "some example string", SecurityProfilesRequestUpdateSecurityProfile()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateSecurityProfileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSecurityProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>security_profile_name</code> | <code>str</code> | The name of the security profile you want to update. |
| <code>body</code> | <code>[SecurityProfilesRequestUpdateSecurityProfile](amazon_iot_device_management/models/security_profiles_request_update_security_profile.py) \| [SecurityProfilesRequestUpdateSecurityProfileDict](amazon_iot_device_management/models/security_profiles_request_update_security_profile.py)</code> | The request body. |
| <code>expected_version</code> | <code>int \| None</code> | The expected version of the security profile. A new version is generated whenever the security profile is updated. If you specify a value that is different from the actual version, a <code>VersionConflictException</code> is thrown.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[UpdateSecurityProfileResponse](amazon_iot_device_management/models/update_security_profile_response.py), [UpdateSecurityProfileErrorBody](amazon_iot_device_management/errors/update_security_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateSecurityProfileResponse](amazon_iot_device_management/models/update_security_profile_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateSecurityProfileErrorBody](amazon_iot_device_management/errors/update_security_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SecurityProfilesForTarget

> Source: [SecurityProfilesForTarget](amazon_iot_device_management/apis/security_profiles_for_target.py)

<details>
<summary><code>def list_security_profiles_for_target(security_profile_target_arn: str, *, next_token: str | None = None, max_results: int | None = None, recursive: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSecurityProfilesForTargetResponse, ListSecurityProfilesForTargetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the Device Defender security profiles attached to a target (thing group).

Requires permission to access the ListSecurityProfilesForTarget action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.security_profiles_for_target.with_raw_response.list_security_profiles_for_target("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSecurityProfilesForTargetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSecurityProfilesForTargetErrorBody
```

**Async**

```python
result = await async_client.security_profiles_for_target.with_raw_response.list_security_profiles_for_target(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSecurityProfilesForTargetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSecurityProfilesForTargetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>security_profile_target_arn</code> | <code>str</code> | The ARN of the target (thing group) whose attached security profiles you want to get. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time.<br>**Default**: <code>None</code> |
| <code>recursive</code> | <code>bool \| None</code> | If true, return child groups too.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListSecurityProfilesForTargetResponse](amazon_iot_device_management/models/list_security_profiles_for_target_response.py), [ListSecurityProfilesForTargetErrorBody](amazon_iot_device_management/errors/list_security_profiles_for_target_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSecurityProfilesForTargetResponse](amazon_iot_device_management/models/list_security_profiles_for_target_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListSecurityProfilesForTargetErrorBody](amazon_iot_device_management/errors/list_security_profiles_for_target_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Streams

> Source: [Streams](amazon_iot_device_management/apis/streams.py)

<details>
<summary><code>def create_stream(stream_id: str, body: StreamsRequest | StreamsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateStreamResponse, CreateStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a stream for delivering one or more large files in chunks over MQTT. A stream transports data bytes in chunks or blocks packaged as MQTT messages from a source like S3. You can have one or more files associated with a stream.

Requires permission to access the CreateStream action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streams.with_raw_response.create_stream(
    "some example string", StreamsRequest(files=[StreamFile()], role_arn="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateStreamResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStreamErrorBody
```

**Async**

```python
result = await async_client.streams.with_raw_response.create_stream(
    "some example string", StreamsRequest(files=[StreamFile()], role_arn="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateStreamResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>stream_id</code> | <code>str</code> | The stream ID. |
| <code>body</code> | <code>[StreamsRequest](amazon_iot_device_management/models/streams_request.py) \| [StreamsRequestDict](amazon_iot_device_management/models/streams_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateStreamResponse](amazon_iot_device_management/models/create_stream_response.py), [CreateStreamErrorBody](amazon_iot_device_management/errors/create_stream_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateStreamResponse](amazon_iot_device_management/models/create_stream_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateStreamErrorBody](amazon_iot_device_management/errors/create_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486, 487 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_stream(stream_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a stream.

Requires permission to access the DeleteStream action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streams.with_raw_response.delete_stream("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStreamErrorBody
```

**Async**

```python
result = await async_client.streams.with_raw_response.delete_stream("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>stream_id</code> | <code>str</code> | The stream ID. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteStreamErrorBody](amazon_iot_device_management/errors/delete_stream_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteStreamErrorBody](amazon_iot_device_management/errors/delete_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_stream(stream_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeStreamResponse, DescribeStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a stream.

Requires permission to access the DescribeStream action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streams.with_raw_response.describe_stream("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeStreamResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeStreamErrorBody
```

**Async**

```python
result = await async_client.streams.with_raw_response.describe_stream("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeStreamResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>stream_id</code> | <code>str</code> | The stream ID. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeStreamResponse](amazon_iot_device_management/models/describe_stream_response.py), [DescribeStreamErrorBody](amazon_iot_device_management/errors/describe_stream_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeStreamResponse](amazon_iot_device_management/models/describe_stream_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeStreamErrorBody](amazon_iot_device_management/errors/describe_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_streams(*, max_results: int | None = None, next_token: str | None = None, is_ascending_order: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListStreamsResponse, ListStreamsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all of the streams in your Amazon Web Services account.

Requires permission to access the ListStreams action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streams.with_raw_response.list_streams()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStreamsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStreamsErrorBody
```

**Async**

```python
result = await async_client.streams.with_raw_response.list_streams()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStreamsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStreamsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at a time.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | A token used to get the next set of results.<br>**Default**: <code>None</code> |
| <code>is_ascending_order</code> | <code>bool \| None</code> | Set to true to return the list of streams in ascending order.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListStreamsResponse](amazon_iot_device_management/models/list_streams_response.py), [ListStreamsErrorBody](amazon_iot_device_management/errors/list_streams_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListStreamsResponse](amazon_iot_device_management/models/list_streams_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListStreamsErrorBody](amazon_iot_device_management/errors/list_streams_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_stream(stream_id: str, body: StreamsRequestUpdateStream | StreamsRequestUpdateStreamDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateStreamResponse, UpdateStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing stream. The stream version will be incremented by one.

Requires permission to access the UpdateStream action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streams.with_raw_response.update_stream("some example string", StreamsRequestUpdateStream())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateStreamResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateStreamErrorBody
```

**Async**

```python
result = await async_client.streams.with_raw_response.update_stream("some example string", StreamsRequestUpdateStream())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateStreamResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>stream_id</code> | <code>str</code> | The stream ID. |
| <code>body</code> | <code>[StreamsRequestUpdateStream](amazon_iot_device_management/models/streams_request_update_stream.py) \| [StreamsRequestUpdateStreamDict](amazon_iot_device_management/models/streams_request_update_stream.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[UpdateStreamResponse](amazon_iot_device_management/models/update_stream_response.py), [UpdateStreamErrorBody](amazon_iot_device_management/errors/update_stream_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateStreamResponse](amazon_iot_device_management/models/update_stream_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateStreamErrorBody](amazon_iot_device_management/errors/update_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_iot_device_management/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags (metadata) you have assigned to the resource.

Requires permission to access the ListTagsForResource action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource. |
| <code>next_token</code> | <code>str \| None</code> | To retrieve the next set of results, the <code>nextToken</code> value from a previous response; otherwise <b>null</b> to receive the first set of results.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListTagsForResourceResponse](amazon_iot_device_management/models/list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_iot_device_management/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_iot_device_management/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_iot_device_management/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(body: TagsRequest | TagsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds to or modifies the tags of the given resource. Tags are metadata which can be used to manage a resource.

Requires permission to access the TagResource action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource(
    TagsRequest(resource_arn="some example string", tags=[TagModel(key="some example string")])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource(
    TagsRequest(resource_arn="some example string", tags=[TagModel(key="some example string")])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TagsRequest](amazon_iot_device_management/models/tags_request.py) \| [TagsRequestDict](amazon_iot_device_management/models/tags_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_iot_device_management/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_iot_device_management/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TargetPolicies

> Source: [TargetPolicies](amazon_iot_device_management/apis/target_policies.py)

<details>
<summary><code>def attach_policy(policy_name: str, body: TargetPoliciesRequest | TargetPoliciesRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AttachPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches the specified policy to the specified principal (certificate or other credential).

Requires permission to access the AttachPolicy action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.target_policies.with_raw_response.attach_policy(
    "some example string", TargetPoliciesRequest(target="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachPolicyErrorBody
```

**Async**

```python
result = await async_client.target_policies.with_raw_response.attach_policy(
    "some example string", TargetPoliciesRequest(target="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>policy_name</code> | <code>str</code> | The name of the policy to attach. |
| <code>body</code> | <code>[TargetPoliciesRequest](amazon_iot_device_management/models/target_policies_request.py) \| [TargetPoliciesRequestDict](amazon_iot_device_management/models/target_policies_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [AttachPolicyErrorBody](amazon_iot_device_management/errors/attach_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AttachPolicyErrorBody](amazon_iot_device_management/errors/attach_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_policy(policy_name: str, body: TargetPoliciesRequestDetachPolicy | TargetPoliciesRequestDetachPolicyDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetachPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detaches a policy from the specified target.

Because of the distributed nature of Amazon Web Services, it can take up to five minutes after a policy is detached before it's ready to be deleted.

Requires permission to access the DetachPolicy action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.target_policies.with_raw_response.detach_policy(
    "some example string", TargetPoliciesRequestDetachPolicy(target="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachPolicyErrorBody
```

**Async**

```python
result = await async_client.target_policies.with_raw_response.detach_policy(
    "some example string", TargetPoliciesRequestDetachPolicy(target="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>policy_name</code> | <code>str</code> | The policy to detach. |
| <code>body</code> | <code>[TargetPoliciesRequestDetachPolicy](amazon_iot_device_management/models/target_policies_request_detach_policy.py) \| [TargetPoliciesRequestDetachPolicyDict](amazon_iot_device_management/models/target_policies_request_detach_policy.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [DetachPolicyErrorBody](amazon_iot_device_management/errors/detach_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetachPolicyErrorBody](amazon_iot_device_management/errors/detach_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TestAuthorization

> Source: [TestAuthorization](amazon_iot_device_management/apis/test_authorization.py)

<details>
<summary><code>def test_authorization(body: TestAuthorizationRequest | TestAuthorizationRequestDict, *, client_id: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TestAuthorizationResponse, TestAuthorizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tests if a specified principal is authorized to perform an IoT action on a specified resource. Use this to test and debug the authorization behavior of devices that connect to the IoT device gateway.

Requires permission to access the TestAuthorization action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.test_authorization.with_raw_response.test_authorization(
    TestAuthorizationRequest(auth_infos=[AuthInfo(resources=["some example string"])])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TestAuthorizationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestAuthorizationErrorBody
```

**Async**

```python
result = await async_client.test_authorization.with_raw_response.test_authorization(
    TestAuthorizationRequest(auth_infos=[AuthInfo(resources=["some example string"])])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TestAuthorizationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestAuthorizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TestAuthorizationRequest](amazon_iot_device_management/models/test_authorization_request.py) \| [TestAuthorizationRequestDict](amazon_iot_device_management/models/test_authorization_request.py)</code> | The request body. |
| <code>client_id</code> | <code>str \| None</code> | The MQTT client ID.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[TestAuthorizationResponse](amazon_iot_device_management/models/test_authorization_response.py), [TestAuthorizationErrorBody](amazon_iot_device_management/errors/test_authorization_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TestAuthorizationResponse](amazon_iot_device_management/models/test_authorization_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[TestAuthorizationErrorBody](amazon_iot_device_management/errors/test_authorization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ThingGroups

> Source: [ThingGroups](amazon_iot_device_management/apis/thing_groups.py)

<details>
<summary><code>def add_thing_to_thing_group(body: ThingGroupsAddThingToThingGroupRequest | ThingGroupsAddThingToThingGroupRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], AddThingToThingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a thing to a thing group.

Requires permission to access the AddThingToThingGroup action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thing_groups.with_raw_response.add_thing_to_thing_group(ThingGroupsAddThingToThingGroupRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddThingToThingGroupErrorBody
```

**Async**

```python
result = await async_client.thing_groups.with_raw_response.add_thing_to_thing_group(
    ThingGroupsAddThingToThingGroupRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddThingToThingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ThingGroupsAddThingToThingGroupRequest](amazon_iot_device_management/models/thing_groups_add_thing_to_thing_group_request.py) \| [ThingGroupsAddThingToThingGroupRequestDict](amazon_iot_device_management/models/thing_groups_add_thing_to_thing_group_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [AddThingToThingGroupErrorBody](amazon_iot_device_management/errors/add_thing_to_thing_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[AddThingToThingGroupErrorBody](amazon_iot_device_management/errors/add_thing_to_thing_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_thing_group(thing_group_name: str, body: ThingGroupsRequest | ThingGroupsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateThingGroupResponse, CreateThingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a thing group.

This is a control plane operation. See Authorization for information about authorizing control plane actions.

Requires permission to access the CreateThingGroup action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thing_groups.with_raw_response.create_thing_group("some example string", ThingGroupsRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateThingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateThingGroupErrorBody
```

**Async**

```python
result = await async_client.thing_groups.with_raw_response.create_thing_group(
    "some example string", ThingGroupsRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateThingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateThingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_group_name</code> | <code>str</code> | The thing group name to create. |
| <code>body</code> | <code>[ThingGroupsRequest](amazon_iot_device_management/models/thing_groups_request.py) \| [ThingGroupsRequestDict](amazon_iot_device_management/models/thing_groups_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateThingGroupResponse](amazon_iot_device_management/models/create_thing_group_response.py), [CreateThingGroupErrorBody](amazon_iot_device_management/errors/create_thing_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateThingGroupResponse](amazon_iot_device_management/models/create_thing_group_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateThingGroupErrorBody](amazon_iot_device_management/errors/create_thing_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_thing_group(thing_group_name: str, *, expected_version: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteThingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a thing group.

Requires permission to access the DeleteThingGroup action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thing_groups.with_raw_response.delete_thing_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteThingGroupErrorBody
```

**Async**

```python
result = await async_client.thing_groups.with_raw_response.delete_thing_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteThingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_group_name</code> | <code>str</code> | The name of the thing group to delete. |
| <code>expected_version</code> | <code>int \| None</code> | The expected version of the thing group to delete.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteThingGroupErrorBody](amazon_iot_device_management/errors/delete_thing_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteThingGroupErrorBody](amazon_iot_device_management/errors/delete_thing_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_thing_group(thing_group_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeThingGroupResponse, DescribeThingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describe a thing group.

Requires permission to access the DescribeThingGroup action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thing_groups.with_raw_response.describe_thing_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeThingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeThingGroupErrorBody
```

**Async**

```python
result = await async_client.thing_groups.with_raw_response.describe_thing_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeThingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeThingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_group_name</code> | <code>str</code> | The name of the thing group. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeThingGroupResponse](amazon_iot_device_management/models/describe_thing_group_response.py), [DescribeThingGroupErrorBody](amazon_iot_device_management/errors/describe_thing_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeThingGroupResponse](amazon_iot_device_management/models/describe_thing_group_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeThingGroupErrorBody](amazon_iot_device_management/errors/describe_thing_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_thing_groups(*, next_token: str | None = None, max_results: int | None = None, parent_group: str | None = None, name_prefix_filter: str | None = None, recursive: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListThingGroupsResponse, ListThingGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the thing groups in your account.

Requires permission to access the ListThingGroups action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thing_groups.with_raw_response.list_thing_groups()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThingGroupsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThingGroupsErrorBody
```

**Async**

```python
result = await async_client.thing_groups.with_raw_response.list_thing_groups()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThingGroupsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThingGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | To retrieve the next set of results, the <code>nextToken</code> value from a previous response; otherwise <b>null</b> to receive the first set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time.<br>**Default**: <code>None</code> |
| <code>parent_group</code> | <code>str \| None</code> | A filter that limits the results to those with the specified parent group.<br>**Default**: <code>None</code> |
| <code>name_prefix_filter</code> | <code>str \| None</code> | A filter that limits the results to those with the specified name prefix.<br>**Default**: <code>None</code> |
| <code>recursive</code> | <code>bool \| None</code> | If true, return child groups as well.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListThingGroupsResponse](amazon_iot_device_management/models/list_thing_groups_response.py), [ListThingGroupsErrorBody](amazon_iot_device_management/errors/list_thing_groups_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListThingGroupsResponse](amazon_iot_device_management/models/list_thing_groups_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListThingGroupsErrorBody](amazon_iot_device_management/errors/list_thing_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_things_in_thing_group(thing_group_name: str, *, recursive: bool | None = None, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListThingsInThingGroupResponse, ListThingsInThingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the things in the specified group.

Requires permission to access the ListThingsInThingGroup action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thing_groups.with_raw_response.list_things_in_thing_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThingsInThingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThingsInThingGroupErrorBody
```

**Async**

```python
result = await async_client.thing_groups.with_raw_response.list_things_in_thing_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThingsInThingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThingsInThingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_group_name</code> | <code>str</code> | The thing group name. |
| <code>recursive</code> | <code>bool \| None</code> | When true, list things in this thing group and in all child groups as well.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | To retrieve the next set of results, the <code>nextToken</code> value from a previous response; otherwise <b>null</b> to receive the first set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListThingsInThingGroupResponse](amazon_iot_device_management/models/list_things_in_thing_group_response.py), [ListThingsInThingGroupErrorBody](amazon_iot_device_management/errors/list_things_in_thing_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListThingsInThingGroupResponse](amazon_iot_device_management/models/list_things_in_thing_group_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListThingsInThingGroupErrorBody](amazon_iot_device_management/errors/list_things_in_thing_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_thing_from_thing_group(body: ThingGroupsRemoveThingFromThingGroupRequest | ThingGroupsRemoveThingFromThingGroupRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RemoveThingFromThingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Remove the specified thing from the specified group.

You must specify either a thingGroupArn or a thingGroupName to identify the thing group and either a thingArn or a thingName to identify the thing to remove from the thing group.

Requires permission to access the RemoveThingFromThingGroup action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thing_groups.with_raw_response.remove_thing_from_thing_group(
    ThingGroupsRemoveThingFromThingGroupRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveThingFromThingGroupErrorBody
```

**Async**

```python
result = await async_client.thing_groups.with_raw_response.remove_thing_from_thing_group(
    ThingGroupsRemoveThingFromThingGroupRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveThingFromThingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ThingGroupsRemoveThingFromThingGroupRequest](amazon_iot_device_management/models/thing_groups_remove_thing_from_thing_group_request.py) \| [ThingGroupsRemoveThingFromThingGroupRequestDict](amazon_iot_device_management/models/thing_groups_remove_thing_from_thing_group_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [RemoveThingFromThingGroupErrorBody](amazon_iot_device_management/errors/remove_thing_from_thing_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[RemoveThingFromThingGroupErrorBody](amazon_iot_device_management/errors/remove_thing_from_thing_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_thing_group(thing_group_name: str, body: ThingGroupsRequestUpdateThingGroup | ThingGroupsRequestUpdateThingGroupDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateThingGroupResponse, UpdateThingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a thing group.

Requires permission to access the UpdateThingGroup action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thing_groups.with_raw_response.update_thing_group(
    "some example string", ThingGroupsRequestUpdateThingGroup(thing_group_properties=ThingGroupProperties())
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateThingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateThingGroupErrorBody
```

**Async**

```python
result = await async_client.thing_groups.with_raw_response.update_thing_group(
    "some example string", ThingGroupsRequestUpdateThingGroup(thing_group_properties=ThingGroupProperties())
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateThingGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateThingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_group_name</code> | <code>str</code> | The thing group to update. |
| <code>body</code> | <code>[ThingGroupsRequestUpdateThingGroup](amazon_iot_device_management/models/thing_groups_request_update_thing_group.py) \| [ThingGroupsRequestUpdateThingGroupDict](amazon_iot_device_management/models/thing_groups_request_update_thing_group.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[UpdateThingGroupResponse](amazon_iot_device_management/models/update_thing_group_response.py), [UpdateThingGroupErrorBody](amazon_iot_device_management/errors/update_thing_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateThingGroupResponse](amazon_iot_device_management/models/update_thing_group_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateThingGroupErrorBody](amazon_iot_device_management/errors/update_thing_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_thing_groups_for_thing(body: ThingGroupsUpdateThingGroupsForThingRequest | ThingGroupsUpdateThingGroupsForThingRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateThingGroupsForThingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the groups to which the thing belongs.

Requires permission to access the UpdateThingGroupsForThing action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thing_groups.with_raw_response.update_thing_groups_for_thing(
    ThingGroupsUpdateThingGroupsForThingRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateThingGroupsForThingErrorBody
```

**Async**

```python
result = await async_client.thing_groups.with_raw_response.update_thing_groups_for_thing(
    ThingGroupsUpdateThingGroupsForThingRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateThingGroupsForThingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ThingGroupsUpdateThingGroupsForThingRequest](amazon_iot_device_management/models/thing_groups_update_thing_groups_for_thing_request.py) \| [ThingGroupsUpdateThingGroupsForThingRequestDict](amazon_iot_device_management/models/thing_groups_update_thing_groups_for_thing_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateThingGroupsForThingErrorBody](amazon_iot_device_management/errors/update_thing_groups_for_thing_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateThingGroupsForThingErrorBody](amazon_iot_device_management/errors/update_thing_groups_for_thing_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ThingRegistrationTasks

> Source: [ThingRegistrationTasks](amazon_iot_device_management/apis/thing_registration_tasks.py)

<details>
<summary><code>def describe_thing_registration_task(task_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeThingRegistrationTaskResponse, DescribeThingRegistrationTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a bulk thing provisioning task.

Requires permission to access the DescribeThingRegistrationTask action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thing_registration_tasks.with_raw_response.describe_thing_registration_task("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeThingRegistrationTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeThingRegistrationTaskErrorBody
```

**Async**

```python
result = await async_client.thing_registration_tasks.with_raw_response.describe_thing_registration_task(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeThingRegistrationTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeThingRegistrationTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>str</code> | The task ID. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeThingRegistrationTaskResponse](amazon_iot_device_management/models/describe_thing_registration_task_response.py), [DescribeThingRegistrationTaskErrorBody](amazon_iot_device_management/errors/describe_thing_registration_task_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeThingRegistrationTaskResponse](amazon_iot_device_management/models/describe_thing_registration_task_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeThingRegistrationTaskErrorBody](amazon_iot_device_management/errors/describe_thing_registration_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_thing_registration_task_reports(task_id: str, report_type: ReportTypeOrStr, *, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListThingRegistrationTaskReportsResponse, ListThingRegistrationTaskReportsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Information about the thing registration tasks.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thing_registration_tasks.with_raw_response.list_thing_registration_task_reports(
    "some example string", ReportType.ERRORS
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThingRegistrationTaskReportsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThingRegistrationTaskReportsErrorBody
```

**Async**

```python
result = await async_client.thing_registration_tasks.with_raw_response.list_thing_registration_task_reports(
    "some example string", ReportType.ERRORS
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThingRegistrationTaskReportsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThingRegistrationTaskReportsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>str</code> | The id of the task. |
| <code>report_type</code> | <code>[ReportTypeOrStr](amazon_iot_device_management/models/enums/report_type.py)</code> | The type of task report. |
| <code>next_token</code> | <code>str \| None</code> | To retrieve the next set of results, the <code>nextToken</code> value from a previous response; otherwise <b>null</b> to receive the first set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return per request.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListThingRegistrationTaskReportsResponse](amazon_iot_device_management/models/list_thing_registration_task_reports_response.py), [ListThingRegistrationTaskReportsErrorBody](amazon_iot_device_management/errors/list_thing_registration_task_reports_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListThingRegistrationTaskReportsResponse](amazon_iot_device_management/models/list_thing_registration_task_reports_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListThingRegistrationTaskReportsErrorBody](amazon_iot_device_management/errors/list_thing_registration_task_reports_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_thing_registration_tasks(*, next_token: str | None = None, max_results: int | None = None, status: StatusAwsIoTThingRegistrationTasksApiOrStr | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListThingRegistrationTasksResponse, ListThingRegistrationTasksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List bulk thing provisioning tasks.

Requires permission to access the ListThingRegistrationTasks action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thing_registration_tasks.with_raw_response.list_thing_registration_tasks()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThingRegistrationTasksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThingRegistrationTasksErrorBody
```

**Async**

```python
result = await async_client.thing_registration_tasks.with_raw_response.list_thing_registration_tasks()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThingRegistrationTasksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThingRegistrationTasksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | To retrieve the next set of results, the <code>nextToken</code> value from a previous response; otherwise <b>null</b> to receive the first set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusAwsIoTThingRegistrationTasksApiOrStr](amazon_iot_device_management/models/enums/status_aws_io_t_thing_registration_tasks_api.py) \| None</code> | The status of the bulk thing provisioning task.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListThingRegistrationTasksResponse](amazon_iot_device_management/models/list_thing_registration_tasks_response.py), [ListThingRegistrationTasksErrorBody](amazon_iot_device_management/errors/list_thing_registration_tasks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListThingRegistrationTasksResponse](amazon_iot_device_management/models/list_thing_registration_tasks_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListThingRegistrationTasksErrorBody](amazon_iot_device_management/errors/list_thing_registration_tasks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_thing_registration_task(body: ThingRegistrationTasksRequest | ThingRegistrationTasksRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartThingRegistrationTaskResponse, StartThingRegistrationTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a bulk thing provisioning task.

Requires permission to access the StartThingRegistrationTask action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thing_registration_tasks.with_raw_response.start_thing_registration_task(
    ThingRegistrationTasksRequest(
        template_body="some example string",
        input_file_bucket="some example string",
        input_file_key="some example string",
        role_arn="some example string",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartThingRegistrationTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartThingRegistrationTaskErrorBody
```

**Async**

```python
result = await async_client.thing_registration_tasks.with_raw_response.start_thing_registration_task(
    ThingRegistrationTasksRequest(
        template_body="some example string",
        input_file_bucket="some example string",
        input_file_key="some example string",
        role_arn="some example string",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartThingRegistrationTaskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartThingRegistrationTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ThingRegistrationTasksRequest](amazon_iot_device_management/models/thing_registration_tasks_request.py) \| [ThingRegistrationTasksRequestDict](amazon_iot_device_management/models/thing_registration_tasks_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[StartThingRegistrationTaskResponse](amazon_iot_device_management/models/start_thing_registration_task_response.py), [StartThingRegistrationTaskErrorBody](amazon_iot_device_management/errors/start_thing_registration_task_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartThingRegistrationTaskResponse](amazon_iot_device_management/models/start_thing_registration_task_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartThingRegistrationTaskErrorBody](amazon_iot_device_management/errors/start_thing_registration_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_thing_registration_task(task_id: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], StopThingRegistrationTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a bulk thing provisioning task.

Requires permission to access the StopThingRegistrationTask action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thing_registration_tasks.with_raw_response.stop_thing_registration_task("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopThingRegistrationTaskErrorBody
```

**Async**

```python
result = await async_client.thing_registration_tasks.with_raw_response.stop_thing_registration_task(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopThingRegistrationTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>task_id</code> | <code>str</code> | The bulk thing provisioning task ID. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [StopThingRegistrationTaskErrorBody](amazon_iot_device_management/errors/stop_thing_registration_task_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[StopThingRegistrationTaskErrorBody](amazon_iot_device_management/errors/stop_thing_registration_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ThingTypes

> Source: [ThingTypes](amazon_iot_device_management/apis/thing_types.py)

<details>
<summary><code>def create_thing_type(thing_type_name: str, body: ThingTypesRequest | ThingTypesRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateThingTypeResponse, CreateThingTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new thing type.

Requires permission to access the CreateThingType action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thing_types.with_raw_response.create_thing_type("some example string", ThingTypesRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateThingTypeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateThingTypeErrorBody
```

**Async**

```python
result = await async_client.thing_types.with_raw_response.create_thing_type("some example string", ThingTypesRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateThingTypeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateThingTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_type_name</code> | <code>str</code> | The name of the thing type. |
| <code>body</code> | <code>[ThingTypesRequest](amazon_iot_device_management/models/thing_types_request.py) \| [ThingTypesRequestDict](amazon_iot_device_management/models/thing_types_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateThingTypeResponse](amazon_iot_device_management/models/create_thing_type_response.py), [CreateThingTypeErrorBody](amazon_iot_device_management/errors/create_thing_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateThingTypeResponse](amazon_iot_device_management/models/create_thing_type_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateThingTypeErrorBody](amazon_iot_device_management/errors/create_thing_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_thing_type(thing_type_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteThingTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified thing type. You cannot delete a thing type if it has things associated with it. To delete a thing type, first mark it as deprecated by calling DeprecateThingType, then remove any associated things by calling UpdateThing to change the thing type on any associated thing, and finally use DeleteThingType to delete the thing type.

Requires permission to access the DeleteThingType action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thing_types.with_raw_response.delete_thing_type("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteThingTypeErrorBody
```

**Async**

```python
result = await async_client.thing_types.with_raw_response.delete_thing_type("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteThingTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_type_name</code> | <code>str</code> | The name of the thing type. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteThingTypeErrorBody](amazon_iot_device_management/errors/delete_thing_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteThingTypeErrorBody](amazon_iot_device_management/errors/delete_thing_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def deprecate_thing_type(thing_type_name: str, body: ThingTypesDeprecateRequest | ThingTypesDeprecateRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeprecateThingTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deprecates a thing type. You can not associate new things with deprecated thing type.

Requires permission to access the DeprecateThingType action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thing_types.with_raw_response.deprecate_thing_type("some example string", ThingTypesDeprecateRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeprecateThingTypeErrorBody
```

**Async**

```python
result = await async_client.thing_types.with_raw_response.deprecate_thing_type(
    "some example string", ThingTypesDeprecateRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeprecateThingTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_type_name</code> | <code>str</code> | The name of the thing type to deprecate. |
| <code>body</code> | <code>[ThingTypesDeprecateRequest](amazon_iot_device_management/models/thing_types_deprecate_request.py) \| [ThingTypesDeprecateRequestDict](amazon_iot_device_management/models/thing_types_deprecate_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeprecateThingTypeErrorBody](amazon_iot_device_management/errors/deprecate_thing_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeprecateThingTypeErrorBody](amazon_iot_device_management/errors/deprecate_thing_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_thing_type(thing_type_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeThingTypeResponse, DescribeThingTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the specified thing type.

Requires permission to access the DescribeThingType action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thing_types.with_raw_response.describe_thing_type("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeThingTypeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeThingTypeErrorBody
```

**Async**

```python
result = await async_client.thing_types.with_raw_response.describe_thing_type("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeThingTypeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeThingTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_type_name</code> | <code>str</code> | The name of the thing type. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeThingTypeResponse](amazon_iot_device_management/models/describe_thing_type_response.py), [DescribeThingTypeErrorBody](amazon_iot_device_management/errors/describe_thing_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeThingTypeResponse](amazon_iot_device_management/models/describe_thing_type_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeThingTypeErrorBody](amazon_iot_device_management/errors/describe_thing_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_thing_types(*, next_token: str | None = None, max_results: int | None = None, thing_type_name: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListThingTypesResponse, ListThingTypesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the existing thing types.

Requires permission to access the ListThingTypes action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thing_types.with_raw_response.list_thing_types()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThingTypesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThingTypesErrorBody
```

**Async**

```python
result = await async_client.thing_types.with_raw_response.list_thing_types()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThingTypesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThingTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | To retrieve the next set of results, the <code>nextToken</code> value from a previous response; otherwise <b>null</b> to receive the first set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in this operation.<br>**Default**: <code>None</code> |
| <code>thing_type_name</code> | <code>str \| None</code> | The name of the thing type.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListThingTypesResponse](amazon_iot_device_management/models/list_thing_types_response.py), [ListThingTypesErrorBody](amazon_iot_device_management/errors/list_thing_types_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListThingTypesResponse](amazon_iot_device_management/models/list_thing_types_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListThingTypesErrorBody](amazon_iot_device_management/errors/list_thing_types_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Things

> Source: [Things](amazon_iot_device_management/apis/things.py)

<details>
<summary><code>def attach_thing_principal(thing_name: str, x_amzn_principal: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], AttachThingPrincipalErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches the specified principal to the specified thing. A principal can be X.509 certificates, Amazon Cognito identities or federated identities.

Requires permission to access the AttachThingPrincipal action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.things.with_raw_response.attach_thing_principal("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachThingPrincipalErrorBody
```

**Async**

```python
result = await async_client.things.with_raw_response.attach_thing_principal(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachThingPrincipalErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_name</code> | <code>str</code> | The name of the thing. |
| <code>x_amzn_principal</code> | <code>str</code> | The principal, which can be a certificate ARN (as returned from the CreateCertificate operation) or an Amazon Cognito ID. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [AttachThingPrincipalErrorBody](amazon_iot_device_management/errors/attach_thing_principal_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[AttachThingPrincipalErrorBody](amazon_iot_device_management/errors/attach_thing_principal_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def cancel_job_execution(job_id: str, thing_name: str, body: ThingsJobsCancelRequest | ThingsJobsCancelRequestDict, *, force: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CancelJobExecutionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels the execution of a job for a given thing.

Requires permission to access the CancelJobExecution action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.things.with_raw_response.cancel_job_execution(
    "some example string", "some example string", ThingsJobsCancelRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelJobExecutionErrorBody
```

**Async**

```python
result = await async_client.things.with_raw_response.cancel_job_execution(
    "some example string", "some example string", ThingsJobsCancelRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelJobExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | The ID of the job to be canceled. |
| <code>thing_name</code> | <code>str</code> | The name of the thing whose execution of the job will be canceled. |
| <code>body</code> | <code>[ThingsJobsCancelRequest](amazon_iot_device_management/models/things_jobs_cancel_request.py) \| [ThingsJobsCancelRequestDict](amazon_iot_device_management/models/things_jobs_cancel_request.py)</code> | The request body. |
| <code>force</code> | <code>bool \| None</code> | <p>(Optional) If <code>true</code> the job execution will be canceled if it has status IN_PROGRESS or QUEUED, otherwise the job execution will be canceled only if it has status QUEUED. If you attempt to cancel a job execution that is IN_PROGRESS, and you do not set <code>force</code> to <code>true</code>, then an <code>InvalidStateTransitionException</code> will be thrown. The default is <code>false</code>.</p> <p>Canceling a job execution which is "IN_PROGRESS", will cause the device to be unable to update the job execution status. Use caution and ensure that the device is able to recover to a valid state.</p><br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [CancelJobExecutionErrorBody](amazon_iot_device_management/errors/cancel_job_execution_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CancelJobExecutionErrorBody](amazon_iot_device_management/errors/cancel_job_execution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_thing(thing_name: str, body: ThingsRequest | ThingsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateThingResponse, CreateThingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a thing record in the registry. If this call is made multiple times using the same thing name and configuration, the call will succeed. If this call is made with the same thing name but different configuration a ResourceAlreadyExistsException is thrown.

This is a control plane operation. See Authorization for information about authorizing control plane actions.

Requires permission to access the CreateThing action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.things.with_raw_response.create_thing("some example string", ThingsRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateThingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateThingErrorBody
```

**Async**

```python
result = await async_client.things.with_raw_response.create_thing("some example string", ThingsRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateThingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateThingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_name</code> | <code>str</code> | <p>The name of the thing to create.</p> <p>You can't change a thing's name after you create it. To change a thing's name, you must create a new thing, give it the new name, and then delete the old thing.</p> |
| <code>body</code> | <code>[ThingsRequest](amazon_iot_device_management/models/things_request.py) \| [ThingsRequestDict](amazon_iot_device_management/models/things_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[CreateThingResponse](amazon_iot_device_management/models/create_thing_response.py), [CreateThingErrorBody](amazon_iot_device_management/errors/create_thing_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateThingResponse](amazon_iot_device_management/models/create_thing_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateThingErrorBody](amazon_iot_device_management/errors/create_thing_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_job_execution(job_id: str, thing_name: str, execution_number: int, *, force: bool | None = None, namespace_id: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteJobExecutionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a job execution.

Requires permission to access the DeleteJobExecution action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.things.with_raw_response.delete_job_execution("some example string", "some example string", 1)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteJobExecutionErrorBody
```

**Async**

```python
result = await async_client.things.with_raw_response.delete_job_execution(
    "some example string", "some example string", 1
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteJobExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | The ID of the job whose execution on a particular device will be deleted. |
| <code>thing_name</code> | <code>str</code> | The name of the thing whose job execution will be deleted. |
| <code>execution_number</code> | <code>int</code> | <p>The ID of the job execution to be deleted. The <code>executionNumber</code> refers to the execution of a particular job on a particular device.</p> <p>Note that once a job execution is deleted, the <code>executionNumber</code> may be reused by IoT, so be sure you get and use the correct value here.</p> |
| <code>force</code> | <code>bool \| None</code> | <p>(Optional) When true, you can delete a job execution which is "IN_PROGRESS". Otherwise, you can only delete a job execution which is in a terminal state ("SUCCEEDED", "FAILED", "REJECTED", "REMOVED" or "CANCELED") or an exception will occur. The default is false.</p> <note> <p>Deleting a job execution which is "IN_PROGRESS", will cause the device to be unable to access job information or update the job execution status. Use caution and ensure that the device is able to recover to a valid state.</p> </note><br>**Default**: <code>None</code> |
| <code>namespace_id</code> | <code>str \| None</code> | <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain the value in the following format.</p> <p> <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p> <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note><br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [DeleteJobExecutionErrorBody](amazon_iot_device_management/errors/delete_job_execution_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteJobExecutionErrorBody](amazon_iot_device_management/errors/delete_job_execution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_thing(thing_name: str, *, expected_version: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteThingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified thing. Returns successfully with no error if the deletion is successful or you specify a thing that doesn't exist.

Requires permission to access the DeleteThing action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.things.with_raw_response.delete_thing("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteThingErrorBody
```

**Async**

```python
result = await async_client.things.with_raw_response.delete_thing("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteThingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_name</code> | <code>str</code> | The name of the thing to delete. |
| <code>expected_version</code> | <code>int \| None</code> | The expected version of the thing record in the registry. If the version of the record in the registry does not match the expected version specified in the request, the <code>DeleteThing</code> request is rejected with a <code>VersionConflictException</code>.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteThingErrorBody](amazon_iot_device_management/errors/delete_thing_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteThingErrorBody](amazon_iot_device_management/errors/delete_thing_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_job_execution(job_id: str, thing_name: str, *, execution_number: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeJobExecutionResponse, DescribeJobExecutionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a job execution.

Requires permission to access the DescribeJobExecution action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.things.with_raw_response.describe_job_execution("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeJobExecutionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeJobExecutionErrorBody
```

**Async**

```python
result = await async_client.things.with_raw_response.describe_job_execution(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeJobExecutionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeJobExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>str</code> | The unique identifier you assigned to this job when it was created. |
| <code>thing_name</code> | <code>str</code> | The name of the thing on which the job execution is running. |
| <code>execution_number</code> | <code>int \| None</code> | A string (consisting of the digits "0" through "9" which is used to specify a particular job execution on a particular device.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeJobExecutionResponse](amazon_iot_device_management/models/describe_job_execution_response.py), [DescribeJobExecutionErrorBody](amazon_iot_device_management/errors/describe_job_execution_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeJobExecutionResponse](amazon_iot_device_management/models/describe_job_execution_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeJobExecutionErrorBody](amazon_iot_device_management/errors/describe_job_execution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_thing(thing_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeThingResponse, DescribeThingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the specified thing.

Requires permission to access the DescribeThing action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.things.with_raw_response.describe_thing("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeThingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeThingErrorBody
```

**Async**

```python
result = await async_client.things.with_raw_response.describe_thing("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeThingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeThingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_name</code> | <code>str</code> | The name of the thing. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[DescribeThingResponse](amazon_iot_device_management/models/describe_thing_response.py), [DescribeThingErrorBody](amazon_iot_device_management/errors/describe_thing_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeThingResponse](amazon_iot_device_management/models/describe_thing_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeThingErrorBody](amazon_iot_device_management/errors/describe_thing_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_thing_principal(thing_name: str, x_amzn_principal: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DetachThingPrincipalErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detaches the specified principal from the specified thing. A principal can be X.509 certificates, IAM users, groups, and roles, Amazon Cognito identities or federated identities.

This call is asynchronous. It might take several seconds for the detachment to propagate.

Requires permission to access the DetachThingPrincipal action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.things.with_raw_response.detach_thing_principal("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachThingPrincipalErrorBody
```

**Async**

```python
result = await async_client.things.with_raw_response.detach_thing_principal(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachThingPrincipalErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_name</code> | <code>str</code> | The name of the thing. |
| <code>x_amzn_principal</code> | <code>str</code> | If the principal is a certificate, this value must be ARN of the certificate. If the principal is an Amazon Cognito identity, this value must be the ID of the Amazon Cognito identity. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DetachThingPrincipalErrorBody](amazon_iot_device_management/errors/detach_thing_principal_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DetachThingPrincipalErrorBody](amazon_iot_device_management/errors/detach_thing_principal_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_job_executions_for_thing(thing_name: str, *, status: JobExecutionStatusOrStr | None = None, namespace_id: str | None = None, max_results: int | None = None, next_token: str | None = None, job_id: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListJobExecutionsForThingResponse, ListJobExecutionsForThingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the job executions for the specified thing.

Requires permission to access the ListJobExecutionsForThing action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.things.with_raw_response.list_job_executions_for_thing("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListJobExecutionsForThingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListJobExecutionsForThingErrorBody
```

**Async**

```python
result = await async_client.things.with_raw_response.list_job_executions_for_thing("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListJobExecutionsForThingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListJobExecutionsForThingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_name</code> | <code>str</code> | The thing name. |
| <code>status</code> | <code>[JobExecutionStatusOrStr](amazon_iot_device_management/models/enums/job_execution_status.py) \| None</code> | An optional filter that lets you search for jobs that have the specified status.<br>**Default**: <code>None</code> |
| <code>namespace_id</code> | <code>str \| None</code> | <p>The namespace used to indicate that a job is a customer-managed job.</p> <p>When you specify a value for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain the value in the following format.</p> <p> <code>$aws/things/<i>THING_NAME</i>/jobs/<i>JOB_ID</i>/notify-namespace-<i>NAMESPACE_ID</i>/</code> </p> <note> <p>The <code>namespaceId</code> feature is in public preview.</p> </note><br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to be returned per request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>job_id</code> | <code>str \| None</code> | The unique identifier you assigned to this job when it was created.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListJobExecutionsForThingResponse](amazon_iot_device_management/models/list_job_executions_for_thing_response.py), [ListJobExecutionsForThingErrorBody](amazon_iot_device_management/errors/list_job_executions_for_thing_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListJobExecutionsForThingResponse](amazon_iot_device_management/models/list_job_executions_for_thing_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListJobExecutionsForThingErrorBody](amazon_iot_device_management/errors/list_job_executions_for_thing_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_thing_groups_for_thing(thing_name: str, *, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListThingGroupsForThingResponse, ListThingGroupsForThingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the thing groups to which the specified thing belongs.

Requires permission to access the ListThingGroupsForThing action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.things.with_raw_response.list_thing_groups_for_thing("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThingGroupsForThingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThingGroupsForThingErrorBody
```

**Async**

```python
result = await async_client.things.with_raw_response.list_thing_groups_for_thing("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThingGroupsForThingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThingGroupsForThingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_name</code> | <code>str</code> | The thing name. |
| <code>next_token</code> | <code>str \| None</code> | To retrieve the next set of results, the <code>nextToken</code> value from a previous response; otherwise <b>null</b> to receive the first set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListThingGroupsForThingResponse](amazon_iot_device_management/models/list_thing_groups_for_thing_response.py), [ListThingGroupsForThingErrorBody](amazon_iot_device_management/errors/list_thing_groups_for_thing_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListThingGroupsForThingResponse](amazon_iot_device_management/models/list_thing_groups_for_thing_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListThingGroupsForThingErrorBody](amazon_iot_device_management/errors/list_thing_groups_for_thing_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_thing_principals(thing_name: str, *, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListThingPrincipalsResponse, ListThingPrincipalsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the principals associated with the specified thing. A principal can be X.509 certificates, IAM users, groups, and roles, Amazon Cognito identities or federated identities.

Requires permission to access the ListThingPrincipals action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.things.with_raw_response.list_thing_principals("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThingPrincipalsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThingPrincipalsErrorBody
```

**Async**

```python
result = await async_client.things.with_raw_response.list_thing_principals("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThingPrincipalsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThingPrincipalsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_name</code> | <code>str</code> | The name of the thing. |
| <code>next_token</code> | <code>str \| None</code> | To retrieve the next set of results, the <code>nextToken</code> value from a previous response; otherwise <b>null</b> to receive the first set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in this operation.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListThingPrincipalsResponse](amazon_iot_device_management/models/list_thing_principals_response.py), [ListThingPrincipalsErrorBody](amazon_iot_device_management/errors/list_thing_principals_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListThingPrincipalsResponse](amazon_iot_device_management/models/list_thing_principals_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListThingPrincipalsErrorBody](amazon_iot_device_management/errors/list_thing_principals_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_things(*, next_token: str | None = None, max_results: int | None = None, attribute_name: str | None = None, attribute_value: str | None = None, thing_type_name: str | None = None, use_prefix_attribute_value: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListThingsResponse, ListThingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists your things. Use the attributeName and attributeValue parameters to filter your things. For example, calling ListThings with attributeName=Color and attributeValue=Red retrieves all things in the registry that contain an attribute Color with the value Red. For more information, see List Things from the Amazon Web Services IoT Core Developer Guide.

Requires permission to access the ListThings action.

You will not be charged for calling this API if an Access denied error is returned. You will also not be charged if no attributes or pagination token was provided in request and no pagination token and no results were returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.things.with_raw_response.list_things()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThingsErrorBody
```

**Async**

```python
result = await async_client.things.with_raw_response.list_things()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListThingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | To retrieve the next set of results, the <code>nextToken</code> value from a previous response; otherwise <b>null</b> to receive the first set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return in this operation.<br>**Default**: <code>None</code> |
| <code>attribute_name</code> | <code>str \| None</code> | The attribute name used to search for things.<br>**Default**: <code>None</code> |
| <code>attribute_value</code> | <code>str \| None</code> | The attribute value used to search for things.<br>**Default**: <code>None</code> |
| <code>thing_type_name</code> | <code>str \| None</code> | The name of the thing type used to search for things.<br>**Default**: <code>None</code> |
| <code>use_prefix_attribute_value</code> | <code>bool \| None</code> | <p>When <code>true</code>, the action returns the thing resources with attribute values that start with the <code>attributeValue</code> provided.</p> <p>When <code>false</code>, or not present, the action returns only the thing resources with attribute values that match the entire <code>attributeValue</code> provided. </p><br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListThingsResponse](amazon_iot_device_management/models/list_things_response.py), [ListThingsErrorBody](amazon_iot_device_management/errors/list_things_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListThingsResponse](amazon_iot_device_management/models/list_things_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListThingsErrorBody](amazon_iot_device_management/errors/list_things_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_thing(body: ThingsRequestRegisterThing | ThingsRequestRegisterThingDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RegisterThingResponse, RegisterThingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provisions a thing in the device registry. RegisterThing calls other IoT control plane APIs. These calls might exceed your account level IoT Throttling Limits and cause throttle errors. Please contact Amazon Web Services Customer Support to raise your throttling limits if necessary.

Requires permission to access the RegisterThing action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.things.with_raw_response.register_thing(ThingsRequestRegisterThing(template_body="some example string"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RegisterThingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterThingErrorBody
```

**Async**

```python
result = await async_client.things.with_raw_response.register_thing(
    ThingsRequestRegisterThing(template_body="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RegisterThingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterThingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ThingsRequestRegisterThing](amazon_iot_device_management/models/things_request_register_thing.py) \| [ThingsRequestRegisterThingDict](amazon_iot_device_management/models/things_request_register_thing.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[RegisterThingResponse](amazon_iot_device_management/models/register_thing_response.py), [RegisterThingErrorBody](amazon_iot_device_management/errors/register_thing_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RegisterThingResponse](amazon_iot_device_management/models/register_thing_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RegisterThingErrorBody](amazon_iot_device_management/errors/register_thing_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_thing(thing_name: str, body: ThingsRequestUpdateThing | ThingsRequestUpdateThingDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateThingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the data for a thing.

Requires permission to access the UpdateThing action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.things.with_raw_response.update_thing("some example string", ThingsRequestUpdateThing())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateThingErrorBody
```

**Async**

```python
result = await async_client.things.with_raw_response.update_thing("some example string", ThingsRequestUpdateThing())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateThingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_name</code> | <code>str</code> | <p>The name of the thing to update.</p> <p>You can't change a thing's name. To change a thing's name, you must create a new thing, give it the new name, and then delete the old thing.</p> |
| <code>body</code> | <code>[ThingsRequestUpdateThing](amazon_iot_device_management/models/things_request_update_thing.py) \| [ThingsRequestUpdateThingDict](amazon_iot_device_management/models/things_request_update_thing.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateThingErrorBody](amazon_iot_device_management/errors/update_thing_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateThingErrorBody](amazon_iot_device_management/errors/update_thing_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TransferCertificate

> Source: [TransferCertificate](amazon_iot_device_management/apis/transfer_certificate.py)

<details>
<summary><code>def transfer_certificate(certificate_id: str, target_aws_account: str, body: TransferCertificateTargetAwsAccountRequest | TransferCertificateTargetAwsAccountRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TransferCertificateResponse, TransferCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Transfers the specified certificate to the specified Amazon Web Services account.

Requires permission to access the TransferCertificate action.

You can cancel the transfer until it is acknowledged by the recipient.

No notification is sent to the transfer destination's account. It is up to the caller to notify the transfer target.

The certificate being transferred must not be in the ACTIVE state. You can use the UpdateCertificate action to deactivate it.

The certificate must not have any policies attached to it. You can use the DetachPolicy action to detach them.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.transfer_certificate.with_raw_response.transfer_certificate(
    "some example string", "some example string", TransferCertificateTargetAwsAccountRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TransferCertificateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TransferCertificateErrorBody
```

**Async**

```python
result = await async_client.transfer_certificate.with_raw_response.transfer_certificate(
    "some example string", "some example string", TransferCertificateTargetAwsAccountRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TransferCertificateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TransferCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>certificate_id</code> | <code>str</code> | The ID of the certificate. (The last part of the certificate ARN contains the certificate ID.) |
| <code>target_aws_account</code> | <code>str</code> | The Amazon Web Services account. |
| <code>body</code> | <code>[TransferCertificateTargetAwsAccountRequest](amazon_iot_device_management/models/transfer_certificate_target_aws_account_request.py) \| [TransferCertificateTargetAwsAccountRequestDict](amazon_iot_device_management/models/transfer_certificate_target_aws_account_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[TransferCertificateResponse](amazon_iot_device_management/models/transfer_certificate_response.py), [TransferCertificateErrorBody](amazon_iot_device_management/errors/transfer_certificate_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TransferCertificateResponse](amazon_iot_device_management/models/transfer_certificate_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[TransferCertificateErrorBody](amazon_iot_device_management/errors/transfer_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484, 485, 486, 487 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Untag

> Source: [Untag](amazon_iot_device_management/apis/untag.py)

<details>
<summary><code>def untag_resource(body: UntagRequest | UntagRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the given tags (metadata) from the resource.

Requires permission to access the UntagResource action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.untag.with_raw_response.untag_resource(
    UntagRequest(resource_arn="some example string", tag_keys=["some example string"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.untag.with_raw_response.untag_resource(
    UntagRequest(resource_arn="some example string", tag_keys=["some example string"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UntagRequest](amazon_iot_device_management/models/untag_request.py) \| [UntagRequestDict](amazon_iot_device_management/models/untag_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_iot_device_management/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_iot_device_management/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## V2LoggingLevel

> Source: [V2LoggingLevel](amazon_iot_device_management/apis/v2_logging_level.py)

<details>
<summary><code>def delete_v2_logging_level(target_type: LogTargetTypeOrStr, target_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteV2LoggingLevelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a logging level.

Requires permission to access the DeleteV2LoggingLevel action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.v2_logging_level.with_raw_response.delete_v2_logging_level(LogTargetType.DEFAULT, "some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteV2LoggingLevelErrorBody
```

**Async**

```python
result = await async_client.v2_logging_level.with_raw_response.delete_v2_logging_level(
    LogTargetType.DEFAULT, "some example string"
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteV2LoggingLevelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>target_type</code> | <code>[LogTargetTypeOrStr](amazon_iot_device_management/models/enums/log_target_type.py)</code> | The type of resource for which you are configuring logging. Must be <code>THING_Group</code>. |
| <code>target_name</code> | <code>str</code> | The name of the resource for which you are configuring logging. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [DeleteV2LoggingLevelErrorBody](amazon_iot_device_management/errors/delete_v2_logging_level_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteV2LoggingLevelErrorBody](amazon_iot_device_management/errors/delete_v2_logging_level_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_v2_logging_levels(*, target_type: LogTargetTypeOrStr | None = None, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListV2LoggingLevelsResponse, ListV2LoggingLevelsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists logging levels.

Requires permission to access the ListV2LoggingLevels action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.v2_logging_level.with_raw_response.list_v2_logging_levels()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListV2LoggingLevelsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListV2LoggingLevelsErrorBody
```

**Async**

```python
result = await async_client.v2_logging_level.with_raw_response.list_v2_logging_levels()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListV2LoggingLevelsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListV2LoggingLevelsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>target_type</code> | <code>[LogTargetTypeOrStr](amazon_iot_device_management/models/enums/log_target_type.py) \| None</code> | The type of resource for which you are configuring logging. Must be <code>THING_Group</code>.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | To retrieve the next set of results, the <code>nextToken</code> value from a previous response; otherwise <b>null</b> to receive the first set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListV2LoggingLevelsResponse](amazon_iot_device_management/models/list_v2_logging_levels_response.py), [ListV2LoggingLevelsErrorBody](amazon_iot_device_management/errors/list_v2_logging_levels_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListV2LoggingLevelsResponse](amazon_iot_device_management/models/list_v2_logging_levels_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListV2LoggingLevelsErrorBody](amazon_iot_device_management/errors/list_v2_logging_levels_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_v2_logging_level(body: V2LoggingLevelRequest | V2LoggingLevelRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetV2LoggingLevelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the logging level.

Requires permission to access the SetV2LoggingLevel action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.v2_logging_level.with_raw_response.set_v2_logging_level(
    V2LoggingLevelRequest(log_target=LogTargetV2LoggingLevelRequest(), log_level=LogLevelV2LoggingLevelRequest.DEBUG)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetV2LoggingLevelErrorBody
```

**Async**

```python
result = await async_client.v2_logging_level.with_raw_response.set_v2_logging_level(
    V2LoggingLevelRequest(log_target=LogTargetV2LoggingLevelRequest(), log_level=LogLevelV2LoggingLevelRequest.DEBUG)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetV2LoggingLevelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V2LoggingLevelRequest](amazon_iot_device_management/models/v2_logging_level_request.py) \| [V2LoggingLevelRequestDict](amazon_iot_device_management/models/v2_logging_level_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [SetV2LoggingLevelErrorBody](amazon_iot_device_management/errors/set_v2_logging_level_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetV2LoggingLevelErrorBody](amazon_iot_device_management/errors/set_v2_logging_level_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482, 483, 484 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## V2LoggingOptions

> Source: [V2LoggingOptions](amazon_iot_device_management/apis/v2_logging_options.py)

<details>
<summary><code>def get_v2_logging_options(*, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetV2LoggingOptionsResponse, GetV2LoggingOptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the fine grained logging options.

Requires permission to access the GetV2LoggingOptions action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.v2_logging_options.with_raw_response.get_v2_logging_options()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetV2LoggingOptionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetV2LoggingOptionsErrorBody
```

**Async**

```python
result = await async_client.v2_logging_options.with_raw_response.get_v2_logging_options()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetV2LoggingOptionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetV2LoggingOptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[GetV2LoggingOptionsResponse](amazon_iot_device_management/models/get_v2_logging_options_response.py), [GetV2LoggingOptionsErrorBody](amazon_iot_device_management/errors/get_v2_logging_options_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetV2LoggingOptionsResponse](amazon_iot_device_management/models/get_v2_logging_options_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetV2LoggingOptionsErrorBody](amazon_iot_device_management/errors/get_v2_logging_options_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_v2_logging_options(body: V2LoggingOptionsRequest | V2LoggingOptionsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetV2LoggingOptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the logging options for the V2 logging service.

Requires permission to access the SetV2LoggingOptions action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.v2_logging_options.with_raw_response.set_v2_logging_options(V2LoggingOptionsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetV2LoggingOptionsErrorBody
```

**Async**

```python
result = await async_client.v2_logging_options.with_raw_response.set_v2_logging_options(V2LoggingOptionsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetV2LoggingOptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V2LoggingOptionsRequest](amazon_iot_device_management/models/v2_logging_options_request.py) \| [V2LoggingOptionsRequestDict](amazon_iot_device_management/models/v2_logging_options_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;None, [SetV2LoggingOptionsErrorBody](amazon_iot_device_management/errors/set_v2_logging_options_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetV2LoggingOptionsErrorBody](amazon_iot_device_management/errors/set_v2_logging_options_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ViolationEvents

> Source: [ViolationEvents](amazon_iot_device_management/apis/violation_events.py)

<details>
<summary><code>def list_violation_events(start_time: RFC3339DateTime, end_time: RFC3339DateTime, *, thing_name: str | None = None, security_profile_name: str | None = None, behavior_criteria_type: BehaviorCriteriaTypeOrStr | None = None, list_suppressed_alerts: bool | None = None, verification_state: VerificationStateOrStr | None = None, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListViolationEventsResponse, ListViolationEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the Device Defender security profile violations discovered during the given time period. You can use filters to limit the results to those alerts issued for a particular security profile, behavior, or thing (device).

Requires permission to access the ListViolationEvents action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.violation_events.with_raw_response.list_violation_events(
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc), datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListViolationEventsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListViolationEventsErrorBody
```

**Async**

```python
result = await async_client.violation_events.with_raw_response.list_violation_events(
    datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc), datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListViolationEventsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListViolationEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>start_time</code> | <code>RFC3339DateTime</code> | The start time for the alerts to be listed. |
| <code>end_time</code> | <code>RFC3339DateTime</code> | The end time for the alerts to be listed. |
| <code>thing_name</code> | <code>str \| None</code> | A filter to limit results to those alerts caused by the specified thing.<br>**Default**: <code>None</code> |
| <code>security_profile_name</code> | <code>str \| None</code> | A filter to limit results to those alerts generated by the specified security profile.<br>**Default**: <code>None</code> |
| <code>behavior_criteria_type</code> | <code>[BehaviorCriteriaTypeOrStr](amazon_iot_device_management/models/enums/behavior_criteria_type.py) \| None</code> | The criteria for a behavior.<br>**Default**: <code>None</code> |
| <code>list_suppressed_alerts</code> | <code>bool \| None</code> | A list of all suppressed alerts.<br>**Default**: <code>None</code> |
| <code>verification_state</code> | <code>[VerificationStateOrStr](amazon_iot_device_management/models/enums/verification_state.py) \| None</code> | The verification state of the violation (detect alarm).<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to return at one time.<br>**Default**: <code>None</code> |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;[ListViolationEventsResponse](amazon_iot_device_management/models/list_violation_events_response.py), [ListViolationEventsErrorBody](amazon_iot_device_management/errors/list_violation_events_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListViolationEventsResponse](amazon_iot_device_management/models/list_violation_events_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListViolationEventsErrorBody](amazon_iot_device_management/errors/list_violation_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Violations

> Source: [Violations](amazon_iot_device_management/apis/violations.py)

<details>
<summary><code>def put_verification_state_on_violation(violation_id: str, body: ViolationsVerificationStateRequest | ViolationsVerificationStateRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], PutVerificationStateOnViolationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Set a verification state and provide a description of that verification state on a violation (detect alarm).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.violations.with_raw_response.put_verification_state_on_violation(
    "some example string",
    ViolationsVerificationStateRequest(verification_state=VerificationStateAwsIoTViolationsApi.FALSE_POSITIVE),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutVerificationStateOnViolationErrorBody
```

**Async**

```python
result = await async_client.violations.with_raw_response.put_verification_state_on_violation(
    "some example string",
    ViolationsVerificationStateRequest(verification_state=VerificationStateAwsIoTViolationsApi.FALSE_POSITIVE),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutVerificationStateOnViolationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>violation_id</code> | <code>str</code> | The violation ID. |
| <code>body</code> | <code>[ViolationsVerificationStateRequest](amazon_iot_device_management/models/violations_verification_state_request.py) \| [ViolationsVerificationStateRequestDict](amazon_iot_device_management/models/violations_verification_state_request.py)</code> | The request body. |
| <code>x_amz_content_sha256</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_date</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_algorithm</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_credential</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_security_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signature</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>x_amz_signed_headers</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_device_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_device_management/core/results.py)&#91;dict&#91;str, Any&#93;, [PutVerificationStateOnViolationErrorBody](amazon_iot_device_management/errors/put_verification_state_on_violation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[PutVerificationStateOnViolationErrorBody](amazon_iot_device_management/errors/put_verification_state_on_violation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 480, 481, 482 | <code>Any</code> |
| anything unmapped | <code>[RawError](amazon_iot_device_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

