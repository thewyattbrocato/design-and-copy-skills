# CinderPay Webhooks API Reference (Draft)

Draft reference for the CinderPay billing service webhook endpoints. Confirmed facts are documented below; unconfirmed contract details are marked `[TBD]` for engineering to supply before publication.

## Shared contract

- **Base URL:** `[TBD: confirm base URL and TLS requirement]`
- **Authentication:** `[TBD: confirm auth header name, format, and credential scope]`
- **Serialization and headers:** `[TBD: confirm request/response Content-Type and any required or optional headers]`
- **Delivery timeout:** `[TBD: confirm outbound webhook delivery timeout and unit]`
- **Retry policy:** `[TBD: confirm retry triggers, maximum attempts or window, backoff schedule, and terminal failure behavior]`

## Endpoints

### `POST /v2/webhooks`

Registers a webhook for CinderPay events.

#### Headers

| Name | Required | Description |
| --- | --- | --- |
| `[TBD: auth header]` | `[TBD]` | `[TBD: confirm auth header name, format, and accepted credentials]` |
| `[TBD: Content-Type header]` | `[TBD]` | `[TBD: confirm request media type]` |

#### Request body

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `url` | `string` | Required | — | Destination URL for webhook deliveries. `[TBD: confirm allowed schemes, maximum length, and URL validation rules]` |
| `events` | `array<string>` | Required | — | Event names to subscribe to. `[TBD: confirm allowed event names, duplicates, wildcard support, and min/max items]` |
| `secret` | `string` | Optional | `[TBD]` | Secret for the webhook. `[TBD: confirm behavior when omitted, length/format constraints, signing scheme, and response masking]` |
| `active` | `boolean` | Optional | `[TBD]` | Whether the webhook is active. `[TBD: confirm default when omitted]` |

`[TBD: confirm whether any additional request fields are accepted]`

#### Responses

| Outcome | Status code | Body | Description |
| --- | --- | --- | --- |
| Success | `[TBD]` | `[TBD: response payload schema]` | Webhook registered. |
| Error | `[TBD]` | `[TBD: error payload schema]` | `[TBD: confirm error conditions and status codes]` |

#### Example

Example request (JSON syntax and `"active": true` are placeholders illustrating field names and types, not confirmed serialization or defaults):

```http
POST /v2/webhooks
Host: [TBD: host]
[TBD: auth header]
[TBD: Content-Type header]

{
  "url": "<webhook-url>",
  "events": ["<event-name>"],
  "secret": "<secret>",
  "active": true
}
```

Example response:

```http
[TBD: HTTP version and success status code]
[TBD: response Content-Type header]

[TBD: response payload]
```

---

### `GET /v2/webhooks/{id}`

Fetches a registered webhook by identifier.

#### Headers

| Name | Required | Description |
| --- | --- | --- |
| `[TBD: auth header]` | `[TBD]` | `[TBD: confirm auth header name, format, and accepted credentials]` |

#### Path parameters

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `id` | `[TBD]` | Required | — | Identifier of the webhook to fetch. `[TBD: confirm type, format, and validation rules]` |

#### Query parameters

`[TBD: confirm whether any query parameters are supported]`

#### Responses

| Outcome | Status code | Body | Description |
| --- | --- | --- | --- |
| Success | `[TBD]` | `[TBD: response payload schema]` | Matching webhook returned. |
| Error | `[TBD]` | `[TBD: error payload schema]` | `[TBD: confirm error conditions and status codes]` |

#### Example

Example request:

```http
GET /v2/webhooks/<id>
Host: [TBD: host]
[TBD: auth header]
```

Example response:

```http
[TBD: HTTP version and success status code]
[TBD: response Content-Type header]

[TBD: response payload]
```

---

## Engineering confirmation checklist

Before publishing, confirm and replace every `[TBD]` with verified values:

- [ ] Base URL/host, TLS requirements, and request/response `Content-Type` headers
- [ ] Authentication header name, value format, and any required scopes or permissions
- [ ] Request field rules and defaults:
  - [ ] `url`: allowed schemes, ports, length limit, and validation or verification checks
  - [ ] `events`: valid event names, empty-array handling, deduplication, wildcard support, and size limits
  - [ ] `secret`: behavior when omitted, length/format constraints, outbound signing header/algorithm, and whether it is returned, masked, or omitted in responses
  - [ ] `active`: default value when omitted
- [ ] Any additional request fields, request headers, or query parameters (for either endpoint)
- [ ] `id` path parameter type and format
- [ ] Full response payload schemas (field names, types, nullability) for `POST /v2/webhooks` and `GET /v2/webhooks/{id}`
- [ ] All HTTP status codes and error payload schemas for both endpoints (validation, authentication/authorization, not-found, conflict/duplicate, server, and any rate-limit errors)
- [ ] Outbound webhook delivery timeout (value and unit)
- [ ] Outbound webhook retry policy (retryable outcomes, max attempts or time window, backoff schedule, and behavior after retries are exhausted)
