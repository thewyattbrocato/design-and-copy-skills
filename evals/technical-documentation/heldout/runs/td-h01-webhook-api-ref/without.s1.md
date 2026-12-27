Below is a handoff-ready Markdown draft for CinderPay’s two webhook endpoints. Only the service name, endpoint paths/methods, and the four `POST /v2/webhooks` request fields (`url`, `events`, `secret`, `active`) are treated as confirmed; every unconfirmed contract detail—including auth header format, response payload fields, HTTP status codes, timeout, and retry policy—is marked `[TBD]` for engineering to fill in.

---

# CinderPay Webhooks API Reference (v2)

> **Status:** `DRAFT — Pending Engineering Input`  
> **Service:** CinderPay (Billing Service)  
> **Instructions for Engineering:** Replace every `[TBD]` placeholder and complete the [Engineering Fill-In Checklist](#engineering-fill-in-checklist) at the bottom before publishing. Do not ship guessed defaults; confirm exact production behavior and constraints.

## Table of Contents

- [Overview & Conventions](#overview--conventions)
- [Endpoint Summary](#endpoint-summary)
- [Register a Webhook (`POST /v2/webhooks`)](#register-a-webhook)
- [Fetch a Webhook (`GET /v2/webhooks/{id}`)](#fetch-a-webhook)
- [Error Response Format](#error-response-format)
- [Webhook Delivery Policy (Outbound)](#webhook-delivery-policy-outbound)
- [Engineering Fill-In Checklist](#engineering-fill-in-checklist)

---

## Overview & Conventions

| Item | Value | Status |
| :--- | :--- | :--- |
| Base URL (Production) | `[TBD]` | Unconfirmed |
| Base URL (Sandbox / Staging) | `[TBD]` | Unconfirmed |
| Request / Response Format | `[TBD — confirm media type and encoding]` | Unconfirmed |
| Authentication Header Format | `[TBD — confirm header name, scheme, and token format]` | Unconfirmed |
| Authentication Scope / Permissions | `[TBD — confirm required scopes/roles per endpoint]` | Unconfirmed |
| Tenant / Account Scoping | `[TBD — confirm how webhooks are scoped to accounts or environments]` | Unconfirmed |
| Rate Limits | `[TBD — confirm limits, windows, and rate-limit response headers]` | Unconfirmed |
| Idempotency Support | `[TBD — confirm whether POST supports an idempotency header]` | Unconfirmed |

### Authentication

`[TBD — Document exact request header name, value format, credential provisioning flow, and key rotation/expiration behavior. Do not assume Bearer or API-key syntax until confirmed.]`

```http
<TBD_AUTH_HEADER_NAME>: <TBD_AUTH_HEADER_VALUE>
```

---

## Endpoint Summary

| Method | Path | Summary | Status |
| :--- | :--- | :--- | :--- |
| `POST` | `/v2/webhooks` | Register a webhook | Path/method confirmed; contract `[TBD]` |
| `GET` | `/v2/webhooks/{id}` | Fetch a webhook | Path/method confirmed; contract `[TBD]` |

---

## Register a Webhook

`POST /v2/webhooks`

Registers a webhook configuration in CinderPay.

### Request Headers

| Header | Required | Format / Value | Status |
| :--- | :--- | :--- | :--- |
| `<TBD_AUTH_HEADER_NAME>` | `[TBD]` | `[TBD — auth header format]` | Unconfirmed |
| `Content-Type` | `[TBD]` | `[TBD — confirm expected request media type]` | Unconfirmed |
| `<TBD_IDEMPOTENCY_HEADER>` | `[TBD]` | `[TBD — confirm if supported, TTL, and replay behavior]` | Unconfirmed |

### Request Body

Confirmed fields are marked **Confirmed**. Engineering must confirm all validation rules, defaults, additional fields, and handling of unknown fields.

| Field | Type | Required | Description & Constraints to Confirm | Status |
| :--- | :--- | :--- | :--- | :--- |
| `url` | `string` | Yes | Destination URL for webhook deliveries. `[TBD: confirm HTTPS requirement, allowed ports/paths, max length, SSRF/private-network restrictions, and whether reachability is verified on registration.]` | Confirmed (constraints `[TBD]`) |
| `events` | `array<string>` | Yes | List of event names to subscribe to. `[TBD: confirm valid event catalog/enum, wildcard support, empty-array behavior, deduplication, and max array length.]` | Confirmed (constraints `[TBD]`) |
| `secret` | `string` | No | Optional webhook secret. `[TBD: confirm purpose/signing algorithm, auto-generation behavior when omitted, min/max length or format rules, and whether it is returned in responses.]` | Confirmed (behavior `[TBD]`) |
| `active` | `boolean` | No | Optional flag indicating whether the webhook is active. `[TBD: confirm default value when omitted and exact effect when set to false.]` | Confirmed (default/behavior `[TBD]`) |
| `[TBD — additional fields]` | `[TBD]` | `[TBD]` | `[TBD: confirm whether any other request fields are accepted and how unrecognized fields are handled (rejected vs. ignored).]` | Unconfirmed |

### Request Example (Confirmed Fields Only)

> **Note:** Placeholder tokens only—replace `<BASE_URL>`, auth header, and example values once confirmed.

```http
POST /v2/webhooks HTTP/1.1
Host: <BASE_URL>
<TBD_AUTH_HEADER_NAME>: <TBD_AUTH_HEADER_VALUE>
Content-Type: <TBD_CONTENT_TYPE>

{
  "url": "<WEBHOOK_URL>",
  "events": ["<EVENT_NAME>"],
  "secret": "<OPTIONAL_SECRET>",
  "active": true
}
```

### Additional Request Behavior to Confirm

- **Duplicate registrations:** `[TBD — can multiple webhooks share the same url, or is url unique per account/event?]`
- **Registration verification:** `[TBD — does CinderPay send a challenge/ping request before accepting or activating the webhook?]`
- **State propagation:** `[TBD — is the webhook immediately eligible for deliveries after POST returns?]`

### Response Status Codes

| Scenario | HTTP Status Code | Notes / Conditions |
| :--- | :--- | :--- |
| Webhook registered | `[TBD]` | `[TBD — confirm success code and whether a Location header is returned]` |
| Invalid or malformed request | `[TBD]` | `[TBD — syntax error, missing required field, invalid url, unknown event, invalid secret/active]` |
| Authentication failure | `[TBD]` | `[TBD — missing, malformed, expired, or invalid credentials]` |
| Authorization failure | `[TBD]` | `[TBD — valid credentials lacking required permission/scope]` |
| Conflict / duplicate webhook | `[TBD]` | `[TBD — confirm if applicable]` |
| Rate limit exceeded | `[TBD]` | `[TBD — confirm if applicable and any retry-after header]` |
| Internal / server error | `[TBD]` | `[TBD — unexpected server-side failure]` |
| `[TBD — other status codes]` | `[TBD]` | `[TBD — add any additional status codes returned by this endpoint]` |

### Response Body

`[TBD — Define the complete success response payload schema. Confirm whether the registered fields are echoed back and list any server-generated fields.]`

| Field | Type | Always Present? | Description | Status |
| :--- | :--- | :--- | :--- | :--- |
| `[TBD — identifier field, e.g., id]` | `[TBD]` | `[TBD]` | `[TBD — confirm field name, format, and whether it maps directly to {id} in GET]` | Unconfirmed |
| `[TBD — url]` | `[TBD]` | `[TBD]` | `[TBD — confirm if returned and whether normalized]` | Unconfirmed |
| `[TBD — events]` | `[TBD]` | `[TBD]` | `[TBD — confirm if returned and whether sorted/deduplicated]` | Unconfirmed |
| `[TBD — secret]` | `[TBD]` | `[TBD]` | `[TBD — critical: confirm whether secret is returned in full once, masked, hashed, or omitted]` | Unconfirmed |
| `[TBD — active]` | `[TBD]` | `[TBD]` | `[TBD — confirm if returned and effective value when omitted on request]` | Unconfirmed |
| `[TBD — timestamps / metadata / status fields]` | `[TBD]` | `[TBD]` | `[TBD — list any server-assigned fields, timestamp format, and timezone]` | Unconfirmed |

### Response Headers

| Header | Description | Status |
| :--- | :--- | :--- |
| `Content-Type` | `[TBD]` | Unconfirmed |
| `[TBD — Location / Request ID / Rate-Limit headers]` | `[TBD]` | Unconfirmed |

### Response Example

```json
{
  "_todo": "[TBD — Replace with exact success response JSON payload]"
}
```

---

## Fetch a Webhook

`GET /v2/webhooks/{id}`

Retrieves a registered webhook by its identifier.

### Request Headers

| Header | Required | Format / Value | Status |
| :--- | :--- | :--- | :--- |
| `<TBD_AUTH_HEADER_NAME>` | `[TBD]` | `[TBD — auth header format]` | Unconfirmed |

### Path Parameters

| Parameter | Type | Required | Description & Constraints to Confirm | Status |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `[TBD]` | Yes | Webhook identifier. `[TBD: confirm format, prefix/UUID pattern, length, case sensitivity, and behavior for malformed vs. nonexistent IDs.]` | Name confirmed; format `[TBD]` |

### Query Parameters

`[TBD — Confirm whether any query parameters are supported (none vs. expansion/filtering flags).]`

### Request Example

```http
GET /v2/webhooks/<WEBHOOK_ID> HTTP/1.1
Host: <BASE_URL>
<TBD_AUTH_HEADER_NAME>: <TBD_AUTH_HEADER_VALUE>
```

### Response Status Codes

| Scenario | HTTP Status Code | Notes / Conditions |
| :--- | :--- | :--- |
| Webhook found | `[TBD]` | `[TBD — confirm success code]` |
| Malformed `id` | `[TBD]` | `[TBD — confirm whether handled separately from not found]` |
| Authentication failure | `[TBD]` | `[TBD — missing, malformed, expired, or invalid credentials]` |
| Authorization failure | `[TBD]` | `[TBD — valid credentials lacking required permission/scope]` |
| Webhook not found (or cross-tenant access) | `[TBD]` | `[TBD — confirm status code and whether cross-tenant IDs return not-found vs. forbidden]` |
| Rate limit exceeded | `[TBD]` | `[TBD — confirm if applicable]` |
| Internal / server error | `[TBD]` | `[TBD — unexpected server-side failure]` |
| `[TBD — other status codes]` | `[TBD]` | `[TBD — add any additional status codes returned by this endpoint]` |

### Response Body

`[TBD — Confirm whether GET /v2/webhooks/{id} returns the exact same schema as POST /v2/webhooks, and document any differences—especially whether secret is omitted or masked on GET.]`

| Field | Type | Always Present? | Description | Status |
| :--- | :--- | :--- | :--- | :--- |
| `[TBD — confirm full field list or reference POST schema]` | `[TBD]` | `[TBD]` | `[TBD — highlight any GET-only or omitted fields, including secret visibility policy]` | Unconfirmed |

### Response Headers

| Header | Description | Status |
| :--- | :--- | :--- |
| `Content-Type` | `[TBD]` | Unconfirmed |
| `[TBD — Request ID / Caching / Rate-Limit headers]` | `[TBD]` | Unconfirmed |

### Response Example

```json
{
  "_todo": "[TBD — Replace with exact success response JSON payload]"
}
```

---

## Error Response Format

`[TBD — Document the standard error envelope returned for non-success responses across both endpoints.]`

| Field | Type | Always Present? | Description | Status |
| :--- | :--- | :--- | :--- | :--- |
| `[TBD — error code / type]` | `[TBD]` | `[TBD]` | `[TBD]` | Unconfirmed |
| `[TBD — error message]` | `[TBD]` | `[TBD]` | `[TBD]` | Unconfirmed |
| `[TBD — field-level validation details]` | `[TBD]` | `[TBD]` | `[TBD]` | Unconfirmed |
| `[TBD — request/trace ID]` | `[TBD]` | `[TBD]` | `[TBD]` | Unconfirmed |

```json
{
  "_todo": "[TBD — Replace with exact error response JSON payload]"
}
```

---

## Webhook Delivery Policy (Outbound)

These behaviors apply to outbound webhook deliveries triggered for registered webhooks. All values below are unconfirmed and must be supplied by engineering.

### Timeouts & Delivery Success Criteria

| Setting | Value | Status |
| :--- | :--- | :--- |
| Connection timeout | `[TBD]` | Unconfirmed |
| Request / response timeout | `[TBD]` | Unconfirmed |
| HTTP status codes treated as success | `[TBD — confirm exact codes/range]` | Unconfirmed |
| Redirect handling (`3xx`) | `[TBD — followed (max hops) or treated as failure?]` | Unconfirmed |
| Response body handling | `[TBD — ignored, logged, or truncated at N bytes?]` | Unconfirmed |

### Retry Policy

| Setting | Value | Status |
| :--- | :--- | :--- |
| Retries enabled | `[TBD]` | Unconfirmed |
| Maximum delivery attempts | `[TBD — clarify whether count includes initial attempt]` | Unconfirmed |
| Retry schedule / backoff strategy | `[TBD — fixed, linear, exponential, jitter, exact intervals/caps]` | Unconfirmed |
| Maximum retry window | `[TBD — total duration before giving up]` | Unconfirmed |
| Retryable failures | `[TBD — list HTTP status codes, timeouts, DNS/TLS/network errors]` | Unconfirmed |
| Non-retryable failures | `[TBD — list HTTP status codes that immediately stop retries]` | Unconfirmed |
| Behavior when retries are exhausted | `[TBD — dropped, dead-lettered, auto-set active=false, alert sent, manual replay?]` | Unconfirmed |
| Interaction with `active: false` | `[TBD — confirm whether pending retries are canceled or paused]` | Unconfirmed |

### Outbound Delivery Format & Verification

| Item | Value | Status |
| :--- | :--- | :--- |
| HTTP method & `Content-Type` | `[TBD]` | Unconfirmed |
| Payload envelope fields | `[TBD — event ID, type, timestamp, payload object, API version]` | Unconfirmed |
| Outbound headers | `[TBD — event/delivery ID, signature header, timestamp header, User-Agent]` | Unconfirmed |
| Signature verification algorithm | `[TBD — confirm how secret is used, signed message format, encoding, and replay-window guidance]` | Unconfirmed |
| Delivery guarantees & ordering | `[TBD — at-least-once / deduplication guidance / ordering expectations]` | Unconfirmed |

---

## Engineering Fill-In Checklist

### Core Contract & Auth
- [ ] Base URLs for production and sandbox/staging environments
- [ ] Request and response media types / encoding
- [ ] Auth header name, exact format, credential type, and required scopes/permissions
- [ ] Tenant/account isolation rules and cross-tenant error behavior
- [ ] Rate limits (quotas, headers, behavior when exceeded) and idempotency header support

### Request Validation & Behavior
- [ ] `url` constraints (HTTPS, ports, max length, private-IP/SSRF rules, registration ping/verification)
- [ ] `events` valid event catalog/enum, wildcard rules, empty-array handling, duplicates, max length
- [ ] `secret` purpose, auto-generation rules when omitted, length/format constraints, and rotation plan
- [ ] `active` default when omitted and exact runtime effect of `false`
- [ ] Confirm no additional required or optional request fields exist, and define unknown-field handling
- [ ] `POST /v2/webhooks` duplicate-URL behavior
- [ ] `GET /v2/webhooks/{id}` `id` format and any supported query parameters

### Responses, Status Codes & Errors
- [ ] Complete HTTP status code table for `POST /v2/webhooks`
- [ ] Complete HTTP status code table for `GET /v2/webhooks/{id}`
- [ ] Complete response payload schema and real examples for `POST /v2/webhooks`
- [ ] Complete response payload schema and real examples for `GET /v2/webhooks/{id}`
- [ ] Security policy for returning `secret` in `POST` vs. `GET` responses
- [ ] Standard error response schema and example (including validation error format and trace ID)
- [ ] Notable response headers (e.g., `Location`, request ID, rate-limit headers)

### Timeout, Retry & Outbound Delivery
- [ ] Connection and request/response timeout values
- [ ] Status codes counted as delivery success and redirect (`3xx`) behavior
- [ ] Retry schedule, max attempts, jitter, total retry window, and retryable vs. non-retryable failures
- [ ] Exhaustion behavior (auto-disable `active`, dead-lettering, alerts, replay) and interaction with `active: false`
- [ ] Outbound delivery payload envelope, headers, signature verification spec (if `secret` signs payloads), and ordering/duplication guarantees

---

If you want to send over engineering’s answers once they fill these in—or want this saved as a file in your workspace—share the details and I can turn it into a finalized API reference with complete examples and error tables.
