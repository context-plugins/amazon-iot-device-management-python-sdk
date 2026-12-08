<!-- Generated file — do not edit; regenerated with the SDK. -->

# Things — operations

Accessor: `client.things` · Source: `amazon_iot_device_management/apis/things.py` · 14 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.things.attach_thing_principal

- **Route**: `PUT /things/{thingName}/principals#x-amzn-principal`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def attach_thing_principal(thing_name: str, x_amzn_principal: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`, `x_amzn_principal`
- **Params**: `thing_name` — path `thingName` · `x_amzn_principal` — header `x-amzn-principal` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AttachThingPrincipalErrorBody]`
- **Error**: `AttachThingPrincipalErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AttachThingPrincipalErrorBody` | `amazon_iot_device_management/errors/attach_thing_principal_error.py` |

### client.things.cancel_job_execution

- **Route**: `PUT /things/{thingName}/jobs/{jobId}/cancel`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def cancel_job_execution(job_id: str, thing_name: str, body: ThingsJobsCancelRequest | ThingsJobsCancelRequestDict, *, force: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`, `thing_name`, `body`
- **Params**: `job_id` — path `jobId` · `thing_name` — path `thingName` · `force` — query · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CancelJobExecutionErrorBody]`
- **Error**: `CancelJobExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingsJobsCancelRequest` | `amazon_iot_device_management/models/things_jobs_cancel_request.py` |
| `ThingsJobsCancelRequestDict` | `amazon_iot_device_management/models/things_jobs_cancel_request.py` |
| `CancelJobExecutionErrorBody` | `amazon_iot_device_management/errors/cancel_job_execution_error.py` |

### client.things.create_thing

- **Route**: `POST /things/{thingName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_thing(thing_name: str, body: ThingsRequest | ThingsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`, `body`
- **Params**: `thing_name` — path `thingName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreateThingResponse`
- **Returns (raw)**: `ApiResult[CreateThingResponse, CreateThingErrorBody]`
- **Error**: `CreateThingErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingsRequest` | `amazon_iot_device_management/models/things_request.py` |
| `ThingsRequestDict` | `amazon_iot_device_management/models/things_request.py` |
| `CreateThingResponse` | `amazon_iot_device_management/models/create_thing_response.py` |
| `CreateThingErrorBody` | `amazon_iot_device_management/errors/create_thing_error.py` |

### client.things.delete_job_execution

- **Route**: `DELETE /things/{thingName}/jobs/{jobId}/executionNumber/{executionNumber}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_job_execution(job_id: str, thing_name: str, execution_number: int, *, force: bool | None = None, namespace_id: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`, `thing_name`, `execution_number`
- **Params**: `job_id` — path `jobId` · `thing_name` — path `thingName` · `execution_number` — path `executionNumber` · `force` — query · `namespace_id` — query `namespaceId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteJobExecutionErrorBody]`
- **Error**: `DeleteJobExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteJobExecutionErrorBody` | `amazon_iot_device_management/errors/delete_job_execution_error.py` |

### client.things.delete_thing

- **Route**: `DELETE /things/{thingName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_thing(thing_name: str, *, expected_version: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName` · `expected_version` — query `expectedVersion` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteThingErrorBody]`
- **Error**: `DeleteThingErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteThingErrorBody` | `amazon_iot_device_management/errors/delete_thing_error.py` |

### client.things.describe_job_execution

- **Route**: `GET /things/{thingName}/jobs/{jobId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_job_execution(job_id: str, thing_name: str, *, execution_number: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`, `thing_name`
- **Params**: `job_id` — path `jobId` · `thing_name` — path `thingName` · `execution_number` — query `executionNumber` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeJobExecutionResponse`
- **Returns (raw)**: `ApiResult[DescribeJobExecutionResponse, DescribeJobExecutionErrorBody]`
- **Error**: `DescribeJobExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeJobExecutionResponse` | `amazon_iot_device_management/models/describe_job_execution_response.py` |
| `DescribeJobExecutionErrorBody` | `amazon_iot_device_management/errors/describe_job_execution_error.py` |

### client.things.describe_thing

- **Route**: `GET /things/{thingName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_thing(thing_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeThingResponse`
- **Returns (raw)**: `ApiResult[DescribeThingResponse, DescribeThingErrorBody]`
- **Error**: `DescribeThingErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeThingResponse` | `amazon_iot_device_management/models/describe_thing_response.py` |
| `DescribeThingErrorBody` | `amazon_iot_device_management/errors/describe_thing_error.py` |

### client.things.detach_thing_principal

- **Route**: `DELETE /things/{thingName}/principals#x-amzn-principal`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def detach_thing_principal(thing_name: str, x_amzn_principal: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`, `x_amzn_principal`
- **Params**: `thing_name` — path `thingName` · `x_amzn_principal` — header `x-amzn-principal` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DetachThingPrincipalErrorBody]`
- **Error**: `DetachThingPrincipalErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetachThingPrincipalErrorBody` | `amazon_iot_device_management/errors/detach_thing_principal_error.py` |

### client.things.list_job_executions_for_thing

- **Route**: `GET /things/{thingName}/jobs`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_job_executions_for_thing(thing_name: str, *, status: JobExecutionStatusOrStr | None = None, namespace_id: str | None = None, max_results: int | None = None, next_token: str | None = None, job_id: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName` · `status` — query · `namespace_id` — query `namespaceId` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `job_id` — query `jobId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListJobExecutionsForThingResponse`
- **Returns (raw)**: `ApiResult[ListJobExecutionsForThingResponse, ListJobExecutionsForThingErrorBody]`
- **Error**: `ListJobExecutionsForThingErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `JobExecutionStatusOrStr` | `amazon_iot_device_management/models/enums/job_execution_status.py` |
| `ListJobExecutionsForThingResponse` | `amazon_iot_device_management/models/list_job_executions_for_thing_response.py` |
| `ListJobExecutionsForThingErrorBody` | `amazon_iot_device_management/errors/list_job_executions_for_thing_error.py` |

### client.things.list_thing_groups_for_thing

- **Route**: `GET /things/{thingName}/thing-groups`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_thing_groups_for_thing(thing_name: str, *, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListThingGroupsForThingResponse`
- **Returns (raw)**: `ApiResult[ListThingGroupsForThingResponse, ListThingGroupsForThingErrorBody]`
- **Error**: `ListThingGroupsForThingErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListThingGroupsForThingResponse` | `amazon_iot_device_management/models/list_thing_groups_for_thing_response.py` |
| `ListThingGroupsForThingErrorBody` | `amazon_iot_device_management/errors/list_thing_groups_for_thing_error.py` |

### client.things.list_thing_principals

- **Route**: `GET /things/{thingName}/principals`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_thing_principals(thing_name: str, *, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListThingPrincipalsResponse`
- **Returns (raw)**: `ApiResult[ListThingPrincipalsResponse, ListThingPrincipalsErrorBody]`
- **Error**: `ListThingPrincipalsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListThingPrincipalsResponse` | `amazon_iot_device_management/models/list_thing_principals_response.py` |
| `ListThingPrincipalsErrorBody` | `amazon_iot_device_management/errors/list_thing_principals_error.py` |

### client.things.list_things

- **Route**: `GET /things`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_things(*, next_token: str | None = None, max_results: int | None = None, attribute_name: str | None = None, attribute_value: str | None = None, thing_type_name: str | None = None, use_prefix_attribute_value: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `attribute_name` — query `attributeName` · `attribute_value` — query `attributeValue` · `thing_type_name` — query `thingTypeName` · `use_prefix_attribute_value` — query `usePrefixAttributeValue` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListThingsResponse`
- **Returns (raw)**: `ApiResult[ListThingsResponse, ListThingsErrorBody]`
- **Error**: `ListThingsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListThingsResponse` | `amazon_iot_device_management/models/list_things_response.py` |
| `ListThingsErrorBody` | `amazon_iot_device_management/errors/list_things_error.py` |

### client.things.register_thing

- **Route**: `POST /things`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def register_thing(body: ThingsRequestRegisterThing | ThingsRequestRegisterThingDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `RegisterThingResponse`
- **Returns (raw)**: `ApiResult[RegisterThingResponse, RegisterThingErrorBody]`
- **Error**: `RegisterThingErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingsRequestRegisterThing` | `amazon_iot_device_management/models/things_request_register_thing.py` |
| `ThingsRequestRegisterThingDict` | `amazon_iot_device_management/models/things_request_register_thing.py` |
| `RegisterThingResponse` | `amazon_iot_device_management/models/register_thing_response.py` |
| `RegisterThingErrorBody` | `amazon_iot_device_management/errors/register_thing_error.py` |

### client.things.update_thing

- **Route**: `PATCH /things/{thingName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_thing(thing_name: str, body: ThingsRequestUpdateThing | ThingsRequestUpdateThingDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`, `body`
- **Params**: `thing_name` — path `thingName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateThingErrorBody]`
- **Error**: `UpdateThingErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingsRequestUpdateThing` | `amazon_iot_device_management/models/things_request_update_thing.py` |
| `ThingsRequestUpdateThingDict` | `amazon_iot_device_management/models/things_request_update_thing.py` |
| `UpdateThingErrorBody` | `amazon_iot_device_management/errors/update_thing_error.py` |

