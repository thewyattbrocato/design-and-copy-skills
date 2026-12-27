# CinderPay Webhooks API Reference (Draft)

> **Status:** Draft — awaiting engineering input  
> **Service:** CinderPay (Billing Service)  
> **Endpoints covered:** `POST /v2/webhooks`, `GET /v2/webhooks/{id}`  
> **Markers:** **Confirmed** = agreed input for this draft; **TBD** = unconfirmed and must be filled in by engineering before publication.

---

## Endpoints Overview

| Method | Path | Purpose | Status |
|---|---|---|---|
| `POST` | `/v2/webhooks` | Register a webhook | Draft (request fields partially confirmed) |
| `GET` | `/v2/webhooks/{id}` | Fetch a webhook by ID | Draft |

---

## 1. Common Conventions *(TBD — Engineering to Confirm)*

| Item | Value / Spec | Engineering Action |
|---|---|---|
| Base URL (Production) | `TBD` | Provide full base URL (confirm whether `/v2` is part of the path or base URL). |
| Base URL (Sandbox / Staging) | `TBD` | Provide non-production base URL, if separate. |
| Authentication Header | `TBD` | Provide exact header name, scheme/format, and credential type. |
| Authorization / Scopes | `TBD` | Specify required permissions, roles, or API key scopes for each endpoint. |
| Tenant / Account Scoping | `TBD` | Confirm how credentials scope webhook ownership and isolate cross-account access. |
| Request Content Type | `TBD` | Confirm required `Content-Type` header (e.g., JSON media type and charset) and max request body size. |
| Response Content Type | `TBD` | Confirm response `Content-Type` header. |
| Idempotency Header | `TBD` | Confirm whether `POST /v2/webhooks` supports an idempotency key header, its name, and retention window. |
| Request / Trace ID Header | `TBD` | Confirm any correlation/request ID header returned in responses for debugging. |
| Rate Limits & Quotas | `TBD` | Confirm request rate limits, rate-limit response headers, and max webhooks allowed per account. |
| API Request Timeout | `TBD` | Confirm server-side request timeout and any recommended client timeout for these endpoints. |

### Shared Error Response Schema *(TBD)*

Engineering to define the standard error body shape returned on `4xx` / `5xx` responses:

```text
TBD — provide exact JSON schema and field descriptions, covering:
- machine-readable error code (field name, type, enum/catalog)
- human-readable error message (field name, type)
- field-level validation error details (structure, if returned)
- request / trace identifier (field name, type)
```

---

## 2. Register a Webhook

`POST /v2/webhooks`

Registers a new webhook endpoint for CinderPay events. *(Confirmed)*

### Request Headers

| Header | Required | Format | Notes |
|---|---|---|---|
| `<TBD: auth header name>` | `TBD` | `TBD` | Confirm auth header name and exact value format. |
| `Content-Type` | `TBD` | `TBD` | Confirm required media type for request body. |
| `<TBD: idempotency header>` | `TBD` | `TBD` | Confirm if supported on registration. |

### Request Body

Confirmed fields:

| Field | Type | Required | Default | Constraints / Validation | Description |
|---|---|---|---|---|---|
| `url` | `string` | Yes | N/A | `TBD` | Destination URL for webhook deliveries. *(Eng: confirm allowed schemes, HTTPS requirement, max length, allowed ports, private-IP/SSRF blocking, and whether reachability/challenge verification runs during registration.)* |
| `events` | `array<string>` | Yes | N/A | `TBD` | List of event types to subscribe to. *(Eng: provide canonical event catalog; confirm empty-array handling, duplicate deduplication, wildcard support, and behavior for unknown event names.)* |
| `secret` | `string` | No | `TBD` | `TBD` | Optional shared secret associated with the webhook. *(Eng: confirm length/character/encoding constraints, and whether omitting it auto-generates a secret or disables signing.)* |
| `active` | `boolean` | No | `TBD` | `TBD` | Controls whether the webhook is active. *(Eng: confirm default value when omitted and exact effect when `false`.)* |

Additional request body questions *(TBD)*:
- Are any other fields accepted (e.g., description, metadata, version pinning)? If so, add them with type, requiredness, default, and constraints.
- How are unknown/unrecognized fields handled (rejected vs. ignored)?

### Request Example *(Placeholders — TBD)*

```http
POST /v2/webhooks HTTP/1.1
Host: <TBD: host>
<TBD: auth-header-name>: <TBD: auth-header-value>
Content-Type: <TBD: content-type>

{
  "url": "<TBD: destination-url>",
  "events": ["<TBD: event-name>"],
  "secret": "<TBD: optional-secret>",
  "active": true
}
```

### Response Body *(TBD)*

No response payload fields are confirmed yet. Engineering to replace the table and skeleton below with the exact response contract.

| Field | Type | Always Present | Nullable | Description |
|---|---|---|---|---|
| `TBD` | `TBD` | `TBD` | `TBD` | Populate all returned fields (e.g., webhook identifier and format, echoed request fields, timestamps, status/health fields, metadata). |

Questions to resolve when defining the response body:
- What is the identifier field name and format (must match `{id}` in `GET /v2/webhooks/{id}`)?
- Are `url`, `events`, and `active` echoed back verbatim (or normalized, e.g., URL/event deduplication)?
- How is `secret` handled in the `POST` response (returned in full once, masked/redacted, omitted, or echoed as supplied)?
- What timestamp format and timezone are used, if timestamps are included?

```text
TBD — replace with exact response JSON example once fields are confirmed.
```

### HTTP Status Codes *(TBD)*

| Code | Condition | Response Body | Notes |
|---|---|---|---|
| `TBD` | Webhook registered | `TBD` | Confirm exact `2xx` status code and any response headers (e.g., `Location`). |
| `TBD` | Malformed request body or invalid field value | `TBD` | Confirm exact `4xx` status code(s) for syntax vs. schema/validation errors. |
| `TBD` | Missing or invalid authentication | `TBD` | Confirm exact `4xx` status code. |
| `TBD` | Authenticated but unauthorized / missing scope | `TBD` | Confirm exact `4xx` status code. |
| `TBD` | Duplicate `url` / resource conflict (if disallowed) | `TBD` | Confirm whether duplicate registrations are allowed, rejected, or upserted. |
| `TBD` | Rate limit or webhook quota exceeded | `TBD` | Confirm exact `4xx` status code and any retry hint header. |
| `TBD` | Server error | `TBD` | Confirm `5xx` error shape and safe retry guidance for callers. |

---

## 3. Fetch a Webhook

`GET /v2/webhooks/{id}`

Fetches a single registered webhook by its identifier. *(Confirmed)*

### Request Headers

| Header | Required | Format | Notes |
|---|---|---|---|
| `<TBD: auth header name>` | `TBD` | `TBD` | Confirm auth header name and exact value format. |
| `Accept` | `TBD` | `TBD` | Confirm whether optional or required. |

### Path Parameters

| Parameter | Type | Required | Format / Constraints | Description |
|---|---|---|---|---|
| `id` | `TBD` | Yes | `TBD` | Webhook identifier. *(Eng: confirm type, prefix/pattern, length, and case sensitivity.)* |

### Query Parameters *(TBD)*

Confirm whether any query parameters are supported (none confirmed).

### Request Example *(Placeholders — TBD)*

```http
GET /v2/webhooks/<TBD: webhook-id> HTTP/1.1
Host: <TBD: host>
<TBD: auth-header-name>: <TBD: auth-header-value>
```

### Response Body *(TBD)*

No response payload fields are confirmed yet. Engineering to populate the exact schema:

| Field | Type | Always Present | Nullable | Description |
|---|---|---|---|---|
| `TBD` | `TBD` | `TBD` | `TBD` | Confirm whether the schema is identical to `POST /v2/webhooks` or differs. |

Specific confirmation needed:
- Is `secret` omitted, masked, redacted, or returned on `GET`? (Flag any difference from `POST`.)
- Are any read-only delivery diagnostics included (e.g., last delivery status or failure count)?

```text
TBD — replace with exact response JSON example once fields are confirmed.
```

### HTTP Status Codes *(TBD)*

| Code | Condition | Response Body | Notes |
|---|---|---|---|
| `TBD` | Webhook found and returned | `TBD` | Confirm exact `2xx` status code. |
| `TBD` | Malformed `{id}` format | `TBD` | Confirm whether invalid format returns a distinct `4xx` code or the same code as not found. |
| `TBD` | Missing or invalid authentication | `TBD` | Confirm exact `4xx` status code. |
| `TBD` | Authenticated but unauthorized / missing scope | `TBD` | Confirm exact `4xx` status code. |
| `TBD` | Webhook not found (or belongs to another account) | `TBD` | Confirm exact `4xx` status code and whether cross-tenant lookups return the same response as missing IDs. |
| `TBD` | Rate limit exceeded | `TBD` | Confirm exact `4xx` status code and any retry hint header. |
| `TBD` | Server error | `TBD` | Confirm `5xx` error shape. |

---

## 4. Webhook Delivery, Timeout, Retry & Security Policy *(TBD — Engineering to Confirm)*

Because `POST /v2/webhooks` registers a destination for outbound billing events and accepts an optional `secret`, engineering should fill in the following operational details before publishing:

### Timeouts

| Setting | Value | Engineering Action |
|---|---|---|
| Connection timeout | `TBD` | Specify TCP/TLS connect timeout for outbound delivery attempts. |
| Read / total request timeout | `TBD` | Specify how long CinderPay waits for the receiver's response before marking an attempt timed out. |
| Receiver acknowledgment expectation | `TBD` | Specify which HTTP status code range constitutes a successful delivery (and whether redirects are followed or treated as failures). |

### Retry Policy

| Setting | Value | Engineering Action |
|---|---|---|
| Retryable failures | `TBD` | List HTTP status codes, network errors, and timeouts that trigger retries vs. permanent failure. |
| Max attempts & retry window | `TBD` | Specify maximum delivery attempts and/or total elapsed retry duration. |
| Backoff & jitter | `TBD` | Document retry interval schedule (e.g., fixed vs. exponential), cap, and jitter behavior. |
| Delivery guarantees & ordering | `TBD` | Confirm delivery semantics (e.g., at-least-once), ordering guarantees, and consumer deduplication field. |
| Exhaustion handling | `TBD` | Confirm what happens after retries are exhausted (e.g., auto-disabling `active`, alerting, dead-letter retention, manual replay). |

### Signing & Secret Handling

| Setting | Value | Engineering Action |
|---|---|---|
| Behavior when `secret` is omitted | `TBD` | Confirm auto-generation vs. unsigned delivery. |
| Signature header name & format | `TBD` | Provide exact header name, encoding, and version/prefix format if any. |
| Signing algorithm & signed payload | `TBD` | Specify algorithm (e.g., HMAC variant) and exact bytes signed (including any timestamp or separator). |
| Replay protection | `TBD` | Specify timestamp header (if any) and recommended verification tolerance window. |
| Secret rotation | `TBD` | Confirm whether rotation or multiple active secrets are supported (and note any related endpoint outside this draft). |

### Outbound Event Envelope & Catalog

| Setting | Value | Engineering Action |
|---|---|---|
| Event catalog | `TBD` | Provide full list of valid strings for `events` and stability/versioning policy. |
| Outbound HTTP method & headers | `TBD` | Confirm HTTP method, content type, event ID, event type, and user-agent headers. |
| Payload envelope schema | `TBD` | Provide top-level fields wrapped around billing event data. |

---

## 5. Engineering Fill-In Checklist

- [ ] **Base URL & Auth:** Environments, auth header name/format, required scopes, tenant isolation
- [ ] **Common HTTP Rules:** `Content-Type`, body limits, rate limits/quotas, idempotency, trace ID header, API request timeout
- [ ] **Error Envelope:** Shared JSON schema for errors and field-level validation failures
- [ ] **`POST /v2/webhooks` Validation:** Constraints for `url`, `events` catalog & edge cases, `secret` format/omission behavior, `active` default, duplicate `url` handling, extra/unknown fields
- [ ] **`GET /v2/webhooks/{id}` Path Param:** Exact format and constraints for `{id}`, query params (confirm none or document)
- [ ] **Response Schemas:** Exact fields for both endpoints, plus `secret` visibility/redaction rules on `POST` vs. `GET`
- [ ] **HTTP Status Codes:** Exact success and error codes for both endpoints
- [ ] **Delivery Timeout & Retry Policy:** Connect/total timeouts, success range, redirect handling, retryable conditions, max attempts, backoff/jitter, exhaustion behavior
- [ ] **Security & Events:** Signing header/algorithm/payload, replay tolerance, outbound event envelope, canonical `events` list

---

If you want this saved to a markdown file in your project once you pick a path, let me know where to put it.
