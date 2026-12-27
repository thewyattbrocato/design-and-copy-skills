# CinderPay Webhooks API Reference (Draft)

Draft API reference for registering and fetching webhooks in the CinderPay billing service. Every item marked `[TBD: ...]` is unconfirmed and must be completed before publishing.

## Base URL and authentication

| Item | Value |
| --- | --- |
| Base URL | `[TBD: confirm base URL for each environment]` |
| Authentication | `[TBD: confirm auth header name, format, and required scopes or permissions]` |
| Request serialization | `[TBD: confirm Content-Type header and body encoding]` |
| Response serialization | `[TBD: confirm Content-Type header and body encoding]` |

---

## Register a webhook

`POST /v2/webhooks`

Registers a webhook for CinderPay.

### Request headers

| Name | Required | Description |
| --- | --- | --- |
| `[TBD: auth header]` | `[TBD: confirm]` | `[TBD: confirm auth scheme and token/key format]` |
| `[TBD: content-type header]` | `[TBD: confirm]` | `[TBD: confirm expected Content-Type value]` |
| `[TBD: other headers]` | `[TBD: confirm]` | `[TBD: confirm whether additional headers (for example, idempotency) are supported]` |

### Request body

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `url` | `string` | Yes | None | Webhook destination URL. `[TBD: confirm allowed schemes, max length, and reachability or verification checks]` |
| `events` | `array<string>` | Yes | None | Event identifiers to subscribe to. `[TBD: confirm allowed event names, duplicate handling, empty-array handling, and max count]` |
| `secret` | `string` | No | `[TBD: confirm default or whether auto-generated when omitted]` | Optional webhook secret. `[TBD: confirm purpose, length/format rules, and storage or masking behavior]` |
| `active` | `boolean` | No | `[TBD: confirm default when omitted]` | Optional active flag. `[TBD: confirm exact behavior when false]` |

### Responses

| Status code | Description | Body |
| --- | --- | --- |
| `[TBD: success status code]` | Webhook registered. | `[TBD: confirm response payload fields, types, and nullability]` |
| `[TBD: error status codes]` | Request rejected or failed. | `[TBD: confirm error response schema and failure causes]` |

### Example

`<base-url>`, `<webhook-url>`, `<event-name>`, `<secret>`, and `true` are placeholders, not documented values or defaults. `secret` and `active` are optional.

```bash
curl -X POST "<base-url>/v2/webhooks" \
  -H "[TBD: auth header]" \
  -H "[TBD: content-type header]" \
  -d '{
    "url": "<webhook-url>",
    "events": ["<event-name>"],
    "secret": "<secret>",
    "active": true
  }'
```

```text
HTTP [TBD: success status code]
[TBD: response headers]

[TBD: response payload schema]
```

---

## Fetch a webhook

`GET /v2/webhooks/{id}`

Fetches a single webhook by ID.

### Request headers

| Name | Required | Description |
| --- | --- | --- |
| `[TBD: auth header]` | `[TBD: confirm]` | `[TBD: confirm auth scheme and token/key format]` |

### Path parameters

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `id` | `[TBD: confirm type]` | Yes | None | Identifier of the webhook to fetch. `[TBD: confirm format and max length]` |

### Query parameters

`[TBD: confirm whether any query parameters are accepted; none are confirmed.]`

### Responses

| Status code | Description | Body |
| --- | --- | --- |
| `[TBD: success status code]` | Webhook retrieved. | `[TBD: confirm response payload fields, types, and whether secret is omitted, masked, or returned]` |
| `[TBD: error status codes]` | Request rejected or webhook not found. | `[TBD: confirm error response schema and failure causes]` |

### Example

`<base-url>` and `<id>` are placeholders.

```bash
curl -X GET "<base-url>/v2/webhooks/<id>" \
  -H "[TBD: auth header]"
```

```text
HTTP [TBD: success status code]
[TBD: response headers]

[TBD: response payload schema]
```

---

## Delivery, timeout, and retry policy

| Behavior | Specification |
| --- | --- |
| Request timeout | `[TBD: confirm connection and read timeout per delivery attempt]` |
| Retry policy | `[TBD: confirm whether failed deliveries retry, max attempts, backoff strategy, and total retry window]` |
| Delivery success criteria | `[TBD: confirm which HTTP responses from the receiver count as delivered]` |
| Repeated-failure handling | `[TBD: confirm whether a webhook is disabled or flagged after repeated failures]` |
| Outbound payload and headers | `[TBD: confirm delivery payload envelope, event/timestamp headers, and signing scheme if secret is used]` |
| Ordering and duplicates | `[TBD: confirm ordering guarantees and duplicate-delivery semantics]` |

---

## Engineering confirmation checklist

- [ ] Base URL(s) for each environment.
- [ ] Auth header name, format, credential type, and required scopes or permissions.
- [ ] Request and response `Content-Type` values, plus any optional request headers (for example, idempotency).
- [ ] Field constraints and defaults: `url` (allowed schemes, max length, verification checks), `events` (valid event catalog, duplicates, empty array, max count), `secret` (purpose, constraints, auto-generation when omitted), and `active` (default when omitted and effect of `false`).
- [ ] Type, format, and max length of `{id}`, plus any query parameters on `GET /v2/webhooks/{id}`.
- [ ] Full response payload schemas for both endpoints, including exact field names, types, nullability, and whether `secret` is omitted, masked, or returned on read.
- [ ] Exact HTTP status codes for success and each error case on both endpoints, the error response body schema, and whether rate limits apply.
- [ ] Outbound delivery contract: per-attempt timeout, retry policy (attempts, backoff, total window), success response criteria, repeated-failure handling, payload envelope, signature/headers, and ordering or duplicate guarantees.
- [ ] Confirm whether list, update, or delete webhook endpoints are documented on this page or out of scope.
