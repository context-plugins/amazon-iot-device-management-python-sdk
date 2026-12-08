<!-- Generated file — do not edit; regenerated with the SDK. -->

# DomainConfigurations — operations

Accessor: `client.domain_configurations` · Source: `amazon_iot_device_management/apis/domain_configurations.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.domain_configurations.create_domain_configuration

- **Route**: `POST /domainConfigurations/{domainConfigurationName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_domain_configuration(domain_configuration_name: str, body: DomainConfigurationsRequest | DomainConfigurationsRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_configuration_name`, `body`
- **Params**: `domain_configuration_name` — path `domainConfigurationName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreateDomainConfigurationResponse`
- **Returns (raw)**: `ApiResult[CreateDomainConfigurationResponse, CreateDomainConfigurationErrorBody]`
- **Error**: `CreateDomainConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486, 487] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainConfigurationsRequest` | `amazon_iot_device_management/models/domain_configurations_request.py` |
| `DomainConfigurationsRequestDict` | `amazon_iot_device_management/models/domain_configurations_request.py` |
| `CreateDomainConfigurationResponse` | `amazon_iot_device_management/models/create_domain_configuration_response.py` |
| `CreateDomainConfigurationErrorBody` | `amazon_iot_device_management/errors/create_domain_configuration_error.py` |

### client.domain_configurations.delete_domain_configuration

- **Route**: `DELETE /domainConfigurations/{domainConfigurationName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_domain_configuration(domain_configuration_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_configuration_name`
- **Params**: `domain_configuration_name` — path `domainConfigurationName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteDomainConfigurationErrorBody]`
- **Error**: `DeleteDomainConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDomainConfigurationErrorBody` | `amazon_iot_device_management/errors/delete_domain_configuration_error.py` |

### client.domain_configurations.describe_domain_configuration

- **Route**: `GET /domainConfigurations/{domainConfigurationName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_domain_configuration(domain_configuration_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_configuration_name`
- **Params**: `domain_configuration_name` — path `domainConfigurationName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeDomainConfigurationResponse`
- **Returns (raw)**: `ApiResult[DescribeDomainConfigurationResponse, DescribeDomainConfigurationErrorBody]`
- **Error**: `DescribeDomainConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDomainConfigurationResponse` | `amazon_iot_device_management/models/describe_domain_configuration_response.py` |
| `DescribeDomainConfigurationErrorBody` | `amazon_iot_device_management/errors/describe_domain_configuration_error.py` |

### client.domain_configurations.list_domain_configurations

- **Route**: `GET /domainConfigurations`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_domain_configurations(*, marker: str | None = None, page_size: int | None = None, service_type: ServiceTypeOrStr | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `marker` — query · `page_size` — query `pageSize` · `service_type` — query `serviceType` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListDomainConfigurationsResponse`
- **Returns (raw)**: `ApiResult[ListDomainConfigurationsResponse, ListDomainConfigurationsErrorBody]`
- **Error**: `ListDomainConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ServiceTypeOrStr` | `amazon_iot_device_management/models/enums/service_type.py` |
| `ListDomainConfigurationsResponse` | `amazon_iot_device_management/models/list_domain_configurations_response.py` |
| `ListDomainConfigurationsErrorBody` | `amazon_iot_device_management/errors/list_domain_configurations_error.py` |

### client.domain_configurations.update_domain_configuration

- **Route**: `PUT /domainConfigurations/{domainConfigurationName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_domain_configuration(domain_configuration_name: str, body: DomainConfigurationsRequestUpdateDomainConfiguration | DomainConfigurationsRequestUpdateDomainConfigurationDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_configuration_name`, `body`
- **Params**: `domain_configuration_name` — path `domainConfigurationName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `UpdateDomainConfigurationResponse`
- **Returns (raw)**: `ApiResult[UpdateDomainConfigurationResponse, UpdateDomainConfigurationErrorBody]`
- **Error**: `UpdateDomainConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485, 486] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainConfigurationsRequestUpdateDomainConfiguration` | `amazon_iot_device_management/models/domain_configurations_request_update_domain_configuration.py` |
| `DomainConfigurationsRequestUpdateDomainConfigurationDict` | `amazon_iot_device_management/models/domain_configurations_request_update_domain_configuration.py` |
| `UpdateDomainConfigurationResponse` | `amazon_iot_device_management/models/update_domain_configuration_response.py` |
| `UpdateDomainConfigurationErrorBody` | `amazon_iot_device_management/errors/update_domain_configuration_error.py` |

