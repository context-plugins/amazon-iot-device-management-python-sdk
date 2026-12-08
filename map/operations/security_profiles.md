<!-- Generated file — do not edit; regenerated with the SDK. -->

# SecurityProfiles — operations

Accessor: `client.security_profiles` · Source: `amazon_iot_device_management/apis/security_profiles.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.security_profiles.attach_security_profile

- **Route**: `PUT /security-profiles/{securityProfileName}/targets#securityProfileTargetArn`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def attach_security_profile(security_profile_name: str, security_profile_target_arn: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `security_profile_name`, `security_profile_target_arn`
- **Params**: `security_profile_name` — path `securityProfileName` · `security_profile_target_arn` — query `securityProfileTargetArn` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AttachSecurityProfileErrorBody]`
- **Error**: `AttachSecurityProfileErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AttachSecurityProfileErrorBody` | `amazon_iot_device_management/errors/attach_security_profile_error.py` |

### client.security_profiles.create_security_profile

- **Route**: `POST /security-profiles/{securityProfileName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_security_profile(security_profile_name: str, body: SecurityProfilesRequest | SecurityProfilesRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `security_profile_name`, `body`
- **Params**: `security_profile_name` — path `securityProfileName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `CreateSecurityProfileResponse`
- **Returns (raw)**: `ApiResult[CreateSecurityProfileResponse, CreateSecurityProfileErrorBody]`
- **Error**: `CreateSecurityProfileErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SecurityProfilesRequest` | `amazon_iot_device_management/models/security_profiles_request.py` |
| `SecurityProfilesRequestDict` | `amazon_iot_device_management/models/security_profiles_request.py` |
| `CreateSecurityProfileResponse` | `amazon_iot_device_management/models/create_security_profile_response.py` |
| `CreateSecurityProfileErrorBody` | `amazon_iot_device_management/errors/create_security_profile_error.py` |

### client.security_profiles.delete_security_profile

- **Route**: `DELETE /security-profiles/{securityProfileName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_security_profile(security_profile_name: str, *, expected_version: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `security_profile_name`
- **Params**: `security_profile_name` — path `securityProfileName` · `expected_version` — query `expectedVersion` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteSecurityProfileErrorBody]`
- **Error**: `DeleteSecurityProfileErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSecurityProfileErrorBody` | `amazon_iot_device_management/errors/delete_security_profile_error.py` |

### client.security_profiles.describe_security_profile

- **Route**: `GET /security-profiles/{securityProfileName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def describe_security_profile(security_profile_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `security_profile_name`
- **Params**: `security_profile_name` — path `securityProfileName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `DescribeSecurityProfileResponse`
- **Returns (raw)**: `ApiResult[DescribeSecurityProfileResponse, DescribeSecurityProfileErrorBody]`
- **Error**: `DescribeSecurityProfileErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeSecurityProfileResponse` | `amazon_iot_device_management/models/describe_security_profile_response.py` |
| `DescribeSecurityProfileErrorBody` | `amazon_iot_device_management/errors/describe_security_profile_error.py` |

### client.security_profiles.detach_security_profile

- **Route**: `DELETE /security-profiles/{securityProfileName}/targets#securityProfileTargetArn`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def detach_security_profile(security_profile_name: str, security_profile_target_arn: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `security_profile_name`, `security_profile_target_arn`
- **Params**: `security_profile_name` — path `securityProfileName` · `security_profile_target_arn` — query `securityProfileTargetArn` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DetachSecurityProfileErrorBody]`
- **Error**: `DetachSecurityProfileErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetachSecurityProfileErrorBody` | `amazon_iot_device_management/errors/detach_security_profile_error.py` |

### client.security_profiles.list_security_profiles

- **Route**: `GET /security-profiles`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_security_profiles(*, next_token: str | None = None, max_results: int | None = None, dimension_name: str | None = None, metric_name: str | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `dimension_name` — query `dimensionName` · `metric_name` — query `metricName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListSecurityProfilesResponse`
- **Returns (raw)**: `ApiResult[ListSecurityProfilesResponse, ListSecurityProfilesErrorBody]`
- **Error**: `ListSecurityProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSecurityProfilesResponse` | `amazon_iot_device_management/models/list_security_profiles_response.py` |
| `ListSecurityProfilesErrorBody` | `amazon_iot_device_management/errors/list_security_profiles_error.py` |

### client.security_profiles.list_targets_for_security_profile

- **Route**: `GET /security-profiles/{securityProfileName}/targets`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_targets_for_security_profile(security_profile_name: str, *, next_token: str | None = None, max_results: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `security_profile_name`
- **Params**: `security_profile_name` — path `securityProfileName` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListTargetsForSecurityProfileResponse`
- **Returns (raw)**: `ApiResult[ListTargetsForSecurityProfileResponse, ListTargetsForSecurityProfileErrorBody]`
- **Error**: `ListTargetsForSecurityProfileErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTargetsForSecurityProfileResponse` | `amazon_iot_device_management/models/list_targets_for_security_profile_response.py` |
| `ListTargetsForSecurityProfileErrorBody` | `amazon_iot_device_management/errors/list_targets_for_security_profile_error.py` |

### client.security_profiles.update_security_profile

- **Route**: `PATCH /security-profiles/{securityProfileName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def update_security_profile(security_profile_name: str, body: SecurityProfilesRequestUpdateSecurityProfile | SecurityProfilesRequestUpdateSecurityProfileDict, *, expected_version: int | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `security_profile_name`, `body`
- **Params**: `security_profile_name` — path `securityProfileName` · `expected_version` — query `expectedVersion` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `UpdateSecurityProfileResponse`
- **Returns (raw)**: `ApiResult[UpdateSecurityProfileResponse, UpdateSecurityProfileErrorBody]`
- **Error**: `UpdateSecurityProfileErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SecurityProfilesRequestUpdateSecurityProfile` | `amazon_iot_device_management/models/security_profiles_request_update_security_profile.py` |
| `SecurityProfilesRequestUpdateSecurityProfileDict` | `amazon_iot_device_management/models/security_profiles_request_update_security_profile.py` |
| `UpdateSecurityProfileResponse` | `amazon_iot_device_management/models/update_security_profile_response.py` |
| `UpdateSecurityProfileErrorBody` | `amazon_iot_device_management/errors/update_security_profile_error.py` |

