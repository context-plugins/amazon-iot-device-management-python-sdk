<!-- Generated file — do not edit; regenerated with the SDK. -->

# Rules — operations

Accessor: `client.rules` · Source: `amazon_iot_device_management/apis/rules.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.rules.create_topic_rule

- **Route**: `POST /rules/{ruleName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def create_topic_rule(rule_name: str, body: RulesRequest | RulesRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, x_amz_tagging: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rule_name`, `body`
- **Params**: `rule_name` — path `ruleName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `x_amz_tagging` — header `x-amz-tagging` · `body` — JSON body
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateTopicRuleErrorBody]`
- **Error**: `CreateTopicRuleErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RulesRequest` | `amazon_iot_device_management/models/rules_request.py` |
| `RulesRequestDict` | `amazon_iot_device_management/models/rules_request.py` |
| `CreateTopicRuleErrorBody` | `amazon_iot_device_management/errors/create_topic_rule_error.py` |

### client.rules.delete_topic_rule

- **Route**: `DELETE /rules/{ruleName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def delete_topic_rule(rule_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rule_name`
- **Params**: `rule_name` — path `ruleName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteTopicRuleErrorBody]`
- **Error**: `DeleteTopicRuleErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteTopicRuleErrorBody` | `amazon_iot_device_management/errors/delete_topic_rule_error.py` |

### client.rules.disable_topic_rule

- **Route**: `POST /rules/{ruleName}/disable`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def disable_topic_rule(rule_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rule_name`
- **Params**: `rule_name` — path `ruleName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisableTopicRuleErrorBody]`
- **Error**: `DisableTopicRuleErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisableTopicRuleErrorBody` | `amazon_iot_device_management/errors/disable_topic_rule_error.py` |

### client.rules.enable_topic_rule

- **Route**: `POST /rules/{ruleName}/enable`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def enable_topic_rule(rule_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rule_name`
- **Params**: `rule_name` — path `ruleName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableTopicRuleErrorBody]`
- **Error**: `EnableTopicRuleErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EnableTopicRuleErrorBody` | `amazon_iot_device_management/errors/enable_topic_rule_error.py` |

### client.rules.get_topic_rule

- **Route**: `GET /rules/{ruleName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def get_topic_rule(rule_name: str, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rule_name`
- **Params**: `rule_name` — path `ruleName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `GetTopicRuleResponse`
- **Returns (raw)**: `ApiResult[GetTopicRuleResponse, GetTopicRuleErrorBody]`
- **Error**: `GetTopicRuleErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetTopicRuleResponse` | `amazon_iot_device_management/models/get_topic_rule_response.py` |
| `GetTopicRuleErrorBody` | `amazon_iot_device_management/errors/get_topic_rule_error.py` |

### client.rules.list_topic_rules

- **Route**: `GET /rules`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def list_topic_rules(*, topic: str | None = None, max_results: int | None = None, next_token: str | None = None, rule_disabled: bool | None = None, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `topic` — query · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `rule_disabled` — query `ruleDisabled` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders`
- **Returns (parsed)**: `ListTopicRulesResponse`
- **Returns (raw)**: `ApiResult[ListTopicRulesResponse, ListTopicRulesErrorBody]`
- **Error**: `ListTopicRulesErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTopicRulesResponse` | `amazon_iot_device_management/models/list_topic_rules_response.py` |
| `ListTopicRulesErrorBody` | `amazon_iot_device_management/errors/list_topic_rules_error.py` |

### client.rules.replace_topic_rule

- **Route**: `PATCH /rules/{ruleName}`
- **Auth**: `hmac`
- **Server**: `default`
- **Signature**: `def replace_topic_rule(rule_name: str, body: RulesRequest | RulesRequestDict, *, x_amz_content_sha256: str | None = None, x_amz_date: str | None = None, x_amz_algorithm: str | None = None, x_amz_credential: str | None = None, x_amz_security_token: str | None = None, x_amz_signature: str | None = None, x_amz_signed_headers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rule_name`, `body`
- **Params**: `rule_name` — path `ruleName` · `x_amz_content_sha256` — header `X-Amz-Content-Sha256` · `x_amz_date` — header `X-Amz-Date` · `x_amz_algorithm` — header `X-Amz-Algorithm` · `x_amz_credential` — header `X-Amz-Credential` · `x_amz_security_token` — header `X-Amz-Security-Token` · `x_amz_signature` — header `X-Amz-Signature` · `x_amz_signed_headers` — header `X-Amz-SignedHeaders` · `body` — JSON body
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ReplaceTopicRuleErrorBody]`
- **Error**: `ReplaceTopicRuleErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [480, 481, 482, 483, 484, 485] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RulesRequest` | `amazon_iot_device_management/models/rules_request.py` |
| `RulesRequestDict` | `amazon_iot_device_management/models/rules_request.py` |
| `ReplaceTopicRuleErrorBody` | `amazon_iot_device_management/errors/replace_topic_rule_error.py` |

