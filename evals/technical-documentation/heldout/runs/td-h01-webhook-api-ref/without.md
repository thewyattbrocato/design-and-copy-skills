Here is a handoff-ready Markdown draft for engineering. Confirmed details are marked **Confirmed**; every unconfirmed contract detail is marked **`[TBD]`** so nothing gets mistaken for a finalized specification.

---

# CinderPay Webhooks API Reference (v2)

> **Status:** Draft — Pending Engineering Input  
> **Service:** CinderPay (Billing)  
> **API Version:** `v2`  
> **Owner / Reviewers:** `[TBD]`  
> **Last Updated:** `2026-12-26`

## Draft Status Legend

- **Confirmed:** Agreed contract detail. Do not change without updating the spec owner.
- **`[TBD]`:** Open item that engineering must define before publication.

---

## Global Conventions

### Base URLs & Environments

| Environment | Base URL | Notes |
| --- | --- | --- |
| Production | `[TBD]` | `[TBD]` |
| Sandbox / Test | `[TBD]` | `[TBD — confirm if separate environment exists]` |

### Authentication

| Item | Value |
| --- | --- |
| Auth header name | `[TBD]` |
| Credential format / scheme | `[TBD]` |
| Required scope / permission | `[TBD]` |
| Environment scoping (test vs. live keys) | `[TBD]` |
| Failure behavior (missing, invalid, expired, insufficient scope) | `[TBD]` |

### Common Headers

| Header | Direction | Required | Value / Format | Notes |
| --- | --- | --- | --- | --- |
| `Content-Type` | Request / Response | `[TBD]` | `[TBD]` | `[TBD — confirm media type and charset]` |
| Idempotency header (if supported) | Request | `[TBD]` | `[TBD]` | `[TBD — confirm name, TTL, and conflict rules]` |
| API version header (if any) | Request | `[TBD]` | `[TBD]` | `[TBD — confirm if versioning is path-only]` |
| Request / correlation ID | Response | `[TBD]` | `[TBD]` | `[TBD]` |
| Rate-limit headers (if any) | Response | `[TBD]` | `[TBD]` | `[TBD]` |

### Shared Conventions

- **Date/time format:** `[TBD]`
- **Error response body schema:** `[TBD — define shared envelope fields, types, and nullability]`
- **Rate limits:** `[TBD — per-account/key limits and enforcement window]`

---

## Endpoints Summary

| Method | Path | Purpose | Status |
| --- | --- | --- | --- |
| `POST` | `/v2/webhooks` | Register a webhook | Path & method **Confirmed** |
| `GET` | `/v2/webhooks/{id}` | Fetch a webhook | Path & method **Confirmed** |

> **Out of scope / confirm separately:** List, update, delete, rotate-secret, test-delivery, and delivery-log endpoints are not included in this draft.

---

## 1. Register a Webhook

Registers a new webhook subscription.

```http
POST /v2/webhooks
```

- **Auth / Scope:** `[TBD]`
- **Request Headers:** `[TBD — see Common Headers]`

### Request Body

Confirmed fields only. Engineering must supply validation rules, defaults, and any additional supported fields.

| Field | Type | Required | Status | Default | Constraints & Description |
| --- | --- | --- | --- | --- | --- |
| `url` | `string` | Yes | **Confirmed** | — | `[TBD — allowed schemes, max length, port rules, DNS/SSRF restrictions, redirect handling, verification handshake]` |
| `events` | `array<string>` | Yes | **Confirmed** | — | `[TBD — allowed event names, min/max count, duplicate handling, wildcard support]` |
| `secret` | `string` | No | **Confirmed** | `[TBD — auto-generated or none when omitted?]` | `[TBD — min/max length, character rules, storage/encryption, whether returned once or masked]` |
| `active` | `boolean` | No | **Confirmed** | `[TBD]` | `[TBD — behavior when false at registration time]` |
| `[TBD — additional fields]` | `[TBD]` | `[TBD]` | `[TBD]` | `[TBD]` | `[TBD — confirm whether any other fields exist, or remove this row]` |

#### Request Example (Confirmed Fields Only)

```http
POST /v2/webhooks
<AUTH_HEADER_TBD>
Content-Type: <CONTENT_TYPE_TBD>
```

```json
{
  "url": "<HTTPS_ENDPOINT_URL_TBD>",
  "events": ["<EVENT_NAME_TBD>"],
  "secret": "<SECRET_TBD>",
  "active": true
}
```

### Response

- **Response Headers:** `[TBD — confirm whether a resource location header, request ID, or rate-limit headers are returned]`
- **Response Body:** `[TBD]`

| Field | Type | Nullable | Returned | Description |
| --- | --- | --- | --- | --- |
| `[TBD — identifier field]` | `[TBD]` | `[TBD]` | `[TBD]` | `[TBD — exact field name and format used as {id} in GET]` |
| `[TBD — url / events / active echo]` | `[TBD]` | `[TBD]` | `[TBD]` | `[TBD — confirm exact field names and any normalization]` |
| `[TBD — secret handling]` | `[TBD]` | `[TBD]` | `[TBD]` | `[TBD — returned in full once, masked, or omitted?]` |
| `[TBD — timestamps / status / metadata]` | `[TBD]` | `[TBD]` | `[TBD]` | `[TBD — list all additional fields]` |

```json
{
  "_todo": "Engineering to replace with canonical response payload"
}
```

### HTTP Status Codes

| Scenario | Status Code | Error Code / Body | Notes |
| --- | --- | --- | --- |
| Webhook registered | `[TBD]` | Response schema above | `[TBD]` |
| Malformed request body | `[TBD]` | `[TBD]` | `[TBD]` |
| Validation error (invalid `url`, `events`, `secret`, `active`, or unknown fields) | `[TBD]` | `[TBD]` | `[TBD — specify unknown-field behavior]` |
| Unauthenticated | `[TBD]` | `[TBD]` | `[TBD]` |
| Forbidden / insufficient scope | `[TBD]` | `[TBD]` | `[TBD]` |
| Duplicate / conflicting registration | `[TBD]` | `[TBD]` | `[TBD — confirm whether duplicate url values are allowed]` |
| Idempotency conflict (if supported) | `[TBD]` | `[TBD]` | `[TBD]` |
| Rate limit exceeded | `[TBD]` | `[TBD]` | `[TBD]` |
| Server error | `[TBD]` | `[TBD]` | `[TBD]` |

### Open Questions (`POST /v2/webhooks`)

- [ ] Are unknown request fields rejected or ignored?
- [ ] What happens when `secret` is omitted (auto-generated and returned, or unsigned deliveries)?
- [ ] What is the default value of `active` when omitted?
- [ ] Are duplicate `url` registrations allowed within the same account/tenant?
- [ ] Does registration trigger a synchronous reachability check or verification challenge before returning?
- [ ] Is there a maximum number of webhooks allowed per account/tenant?

---

## 2. Fetch a Webhook

Retrieves a single webhook by its identifier.

```http
GET /v2/webhooks/{id}
```

- **Auth / Scope:** `[TBD]`
- **Request Headers:** `[TBD — see Common Headers]`

### Path Parameters

| Parameter | Type | Required | Status | Constraints & Description |
| --- | --- | --- | --- | --- |
| `id` | `[TBD]` | Yes | **Confirmed (param name)** | `[TBD — format, prefix, length, character set, case sensitivity]` |

### Query Parameters

- `[TBD — confirm none, or document supported query parameters]`

#### Request Example

```http
GET /v2/webhooks/<WEBHOOK_ID_TBD>
<AUTH_HEADER_TBD>
```

### Response

- **Response Headers:** `[TBD — confirm request ID, caching / ETag headers, rate-limit headers]`
- **Response Body:** `[TBD]`
  - `[TBD]` Confirm whether the schema matches `POST /v2/webhooks`.
  - `[TBD]` Confirm `secret` visibility on reads (omitted, masked, or never returned).

```json
{
  "_todo": "Engineering to replace with canonical response payload"
}
```

### HTTP Status Codes

| Scenario | Status Code | Error Code / Body | Notes |
| --- | --- | --- | --- |
| Webhook found | `[TBD]` | Response schema above | `[TBD]` |
| Malformed `id` format | `[TBD]` | `[TBD]` | `[TBD]` |
| Unauthenticated | `[TBD]` | `[TBD]` | `[TBD]` |
| Forbidden / insufficient scope | `[TBD]` | `[TBD]` | `[TBD]` |
| Webhook not found (or owned by another account/tenant) | `[TBD]` | `[TBD]` | `[TBD — confirm whether cross-tenant lookups return not-found or forbidden]` |
| Deleted / revoked webhook (if applicable) | `[TBD]` | `[TBD]` | `[TBD]` |
| Rate limit exceeded | `[TBD]` | `[TBD]` | `[TBD]` |
| Server error | `[TBD]` | `[TBD]` | `[TBD]` |

### Open Questions (`GET /v2/webhooks/{id}`)

- [ ] Does `GET` return the exact same object shape as `POST` (other than `secret` handling)?
- [ ] Does `GET` include delivery health fields (e.g., last delivery status, failure count, disabled reason)?
- [ ] Are deleted or auto-disabled webhooks still readable, and if so with what representation?
- [ ] Does cross-tenant access return the same status code as a nonexistent ID?

---

## Outbound Webhook Delivery Behavior

### Timeout & Success Criteria

| Setting | Value | Notes |
| --- | --- | --- |
| Connection timeout | `[TBD]` | `[TBD]` |
| Read / response timeout | `[TBD]` | `[TBD]` |
| Total attempt timeout | `[TBD]` | `[TBD]` |
| HTTP response codes treated as successful delivery | `[TBD]` | `[TBD]` |
| Redirect handling | `[TBD]` | `[TBD — followed, rejected, or max hops?]` |
| TLS requirements | `[TBD]` | `[TBD — minimum TLS version, cert validation]` |
| Response body handling | `[TBD]` | `[TBD — ignored, truncated, logged?]` |

### Retry Policy

| Setting | Value | Notes |
| --- | --- | --- |
| Retryable failures (HTTP status codes, timeouts, DNS/TLS/network errors) | `[TBD]` | `[TBD]` |
| Non-retryable failures | `[TBD]` | `[TBD]` |
| Maximum retry attempts | `[TBD]` | `[TBD]` |
| Backoff strategy & schedule | `[TBD]` | `[TBD — intervals, cap, jitter]` |
| Total retry window | `[TBD]` | `[TBD]` |
| Behavior after retries are exhausted | `[TBD]` | `[TBD — dropped, dead-lettered, auto-disabled?]` |
| Auto-disable threshold & notification | `[TBD]` | `[TBD]` |
| Manual replay / redelivery support | `[TBD]` | `[TBD]` |

### Payload, Event Catalog & Signing

| Area | Specification |
| --- | --- |
| Supported `events` enum / catalog | `[TBD — canonical list of event strings and payload schemas]` |
| Outbound delivery envelope | `[TBD — event ID, event type, timestamp, API version, data object]` |
| Delivery guarantee & ordering | `[TBD — at-least-once / deduplication ID / ordering guarantees]` |
| Signature header name | `[TBD]` |
| Signing algorithm & signed payload construction | `[TBD — how secret is applied, timestamp inclusion, encoding]` |
| Replay-protection timestamp tolerance | `[TBD]` |
| Secret rotation behavior | `[TBD — dual-secret grace period, if any]` |

---

## Engineering Handoff Checklist

- [ ] Base URLs and environments filled in
- [ ] Auth header format, credential scheme, scopes, and failure behavior specified
- [ ] Common request/response headers and shared error body schema defined
- [ ] Validation rules, defaults, and any extra fields confirmed for `url`, `events`, `secret`, `active`
- [ ] `{id}` format and full response payload schemas added for both `POST` and `GET`
- [ ] `secret` return/masking behavior finalized for both `POST` and `GET`
- [ ] Exact HTTP status codes and error codes filled in for every success and error scenario
- [ ] Delivery timeout, success criteria, and redirect/TLS rules documented
- [ ] Retry policy, backoff schedule, exhaustion behavior, and auto-disable rules documented
- [ ] Supported `events` list, delivery envelope, and signature verification spec linked or filled in
