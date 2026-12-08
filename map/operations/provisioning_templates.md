<!-- Generated file — do not edit; regenerated with the SDK. -->

# ProvisioningTemplates — operations

Accessor: `client.provisioning_templates` · Source: `amazon_iot_device_management/apis/provisioning_templates.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.provisioning_templates.create_provisioning_claim

- **Route**: `POST /provisioning-templates/{templateName}/provisioning-claim`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_provisioning_claim(template_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_name`
- **Params**: `template_name` — path `templateName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `CreateProvisioningClaimResponse`
- **Returns (raw)**: `ApiResult[CreateProvisioningClaimResponse, CreateProvisioningClaimErrorBody]`
- **Error**: `CreateProvisioningClaimErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateProvisioningClaimResponse` | `amazon_iot_device_management/models/create_provisioning_claim_response.py` |
| `CreateProvisioningClaimErrorBody` | `amazon_iot_device_management/errors/create_provisioning_claim_error.py` |

### client.provisioning_templates.create_provisioning_template

- **Route**: `POST /provisioning-templates`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_provisioning_template(body: ProvisioningTemplatesRequest | ProvisioningTemplatesRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreateProvisioningTemplateResponse`
- **Returns (raw)**: `ApiResult[CreateProvisioningTemplateResponse, CreateProvisioningTemplateErrorBody]`
- **Error**: `CreateProvisioningTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProvisioningTemplatesRequest` | `amazon_iot_device_management/models/provisioning_templates_request.py` |
| `ProvisioningTemplatesRequestDict` | `amazon_iot_device_management/models/provisioning_templates_request.py` |
| `CreateProvisioningTemplateResponse` | `amazon_iot_device_management/models/create_provisioning_template_response.py` |
| `CreateProvisioningTemplateErrorBody` | `amazon_iot_device_management/errors/create_provisioning_template_error.py` |

### client.provisioning_templates.create_provisioning_template_version

- **Route**: `POST /provisioning-templates/{templateName}/versions`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_provisioning_template_version(template_name: str, body: ProvisioningTemplatesVersionsRequest | ProvisioningTemplatesVersionsRequestDict, *, set_as_default: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_name`, `body`
- **Params**: `template_name` — path `templateName` · `set_as_default` — query `setAsDefault` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreateProvisioningTemplateVersionResponse`
- **Returns (raw)**: `ApiResult[CreateProvisioningTemplateVersionResponse, CreateProvisioningTemplateVersionErrorBody]`
- **Error**: `CreateProvisioningTemplateVersionErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProvisioningTemplatesVersionsRequest` | `amazon_iot_device_management/models/provisioning_templates_versions_request.py` |
| `ProvisioningTemplatesVersionsRequestDict` | `amazon_iot_device_management/models/provisioning_templates_versions_request.py` |
| `CreateProvisioningTemplateVersionResponse` | `amazon_iot_device_management/models/create_provisioning_template_version_response.py` |
| `CreateProvisioningTemplateVersionErrorBody` | `amazon_iot_device_management/errors/create_provisioning_template_version_error.py` |

### client.provisioning_templates.delete_provisioning_template

- **Route**: `DELETE /provisioning-templates/{templateName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_provisioning_template(template_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_name`
- **Params**: `template_name` — path `templateName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteProvisioningTemplateErrorBody]`
- **Error**: `DeleteProvisioningTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteProvisioningTemplateErrorBody` | `amazon_iot_device_management/errors/delete_provisioning_template_error.py` |

### client.provisioning_templates.delete_provisioning_template_version

- **Route**: `DELETE /provisioning-templates/{templateName}/versions/{versionId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_provisioning_template_version(template_name: str, version_id: int, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_name`, `version_id`
- **Params**: `template_name` — path `templateName` · `version_id` — path `versionId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteProvisioningTemplateVersionErrorBody]`
- **Error**: `DeleteProvisioningTemplateVersionErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteProvisioningTemplateVersionErrorBody` | `amazon_iot_device_management/errors/delete_provisioning_template_version_error.py` |

### client.provisioning_templates.describe_provisioning_template

- **Route**: `GET /provisioning-templates/{templateName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_provisioning_template(template_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_name`
- **Params**: `template_name` — path `templateName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeProvisioningTemplateResponse`
- **Returns (raw)**: `ApiResult[DescribeProvisioningTemplateResponse, DescribeProvisioningTemplateErrorBody]`
- **Error**: `DescribeProvisioningTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeProvisioningTemplateResponse` | `amazon_iot_device_management/models/describe_provisioning_template_response.py` |
| `DescribeProvisioningTemplateErrorBody` | `amazon_iot_device_management/errors/describe_provisioning_template_error.py` |

### client.provisioning_templates.describe_provisioning_template_version

- **Route**: `GET /provisioning-templates/{templateName}/versions/{versionId}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_provisioning_template_version(template_name: str, version_id: int, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_name`, `version_id`
- **Params**: `template_name` — path `templateName` · `version_id` — path `versionId` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeProvisioningTemplateVersionResponse`
- **Returns (raw)**: `ApiResult[DescribeProvisioningTemplateVersionResponse, DescribeProvisioningTemplateVersionErrorBody]`
- **Error**: `DescribeProvisioningTemplateVersionErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeProvisioningTemplateVersionResponse` | `amazon_iot_device_management/models/describe_provisioning_template_version_response.py` |
| `DescribeProvisioningTemplateVersionErrorBody` | `amazon_iot_device_management/errors/describe_provisioning_template_version_error.py` |

### client.provisioning_templates.list_provisioning_template_versions

- **Route**: `GET /provisioning-templates/{templateName}/versions`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_provisioning_template_versions(template_name: str, *, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_name`
- **Params**: `template_name` — path `templateName` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListProvisioningTemplateVersionsResponse`
- **Returns (raw)**: `ApiResult[ListProvisioningTemplateVersionsResponse, ListProvisioningTemplateVersionsErrorBody]`
- **Error**: `ListProvisioningTemplateVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListProvisioningTemplateVersionsResponse` | `amazon_iot_device_management/models/list_provisioning_template_versions_response.py` |
| `ListProvisioningTemplateVersionsErrorBody` | `amazon_iot_device_management/errors/list_provisioning_template_versions_error.py` |

### client.provisioning_templates.list_provisioning_templates

- **Route**: `GET /provisioning-templates`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_provisioning_templates(*, max_results: int | None = None, next_token: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListProvisioningTemplatesResponse`
- **Returns (raw)**: `ApiResult[ListProvisioningTemplatesResponse, ListProvisioningTemplatesErrorBody]`
- **Error**: `ListProvisioningTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListProvisioningTemplatesResponse` | `amazon_iot_device_management/models/list_provisioning_templates_response.py` |
| `ListProvisioningTemplatesErrorBody` | `amazon_iot_device_management/errors/list_provisioning_templates_error.py` |

### client.provisioning_templates.update_provisioning_template

- **Route**: `PATCH /provisioning-templates/{templateName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_provisioning_template(template_name: str, body: ProvisioningTemplatesRequestUpdateProvisioningTemplate | ProvisioningTemplatesRequestUpdateProvisioningTemplateDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_name`, `body`
- **Params**: `template_name` — path `templateName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateProvisioningTemplateErrorBody]`
- **Error**: `UpdateProvisioningTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProvisioningTemplatesRequestUpdateProvisioningTemplate` | `amazon_iot_device_management/models/provisioning_templates_request_update_provisioning_template.py` |
| `ProvisioningTemplatesRequestUpdateProvisioningTemplateDict` | `amazon_iot_device_management/models/provisioning_templates_request_update_provisioning_template.py` |
| `UpdateProvisioningTemplateErrorBody` | `amazon_iot_device_management/errors/update_provisioning_template_error.py` |

