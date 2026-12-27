# CinderPay Webhooks API Reference (Draft)

Reference draft for the CinderPay billing service webhook endpoints (`POST /v2/webhooks` and `GET /v2/webhooks/{id}`). Only the endpoint paths, HTTP methods, and `POST` request body field names, types, and required status are confirmed. Every `[TBD: ...]` entry requires engineering confirmation before publication.

## Base URL, authentication, and conventions

- **Base URL:** `[TBD: confirm base URL and any environment-specific hosts]`
- **Authentication:** `[TBD: confirm auth header name, format, and required credentials or scopes]`
- **Request headers:** `[TBD: confirm required request headers, including media type (Content-Type) and any versioning or idempotency headers]`
- **Response headers:** `[TBD: confirm standard response headers]`
- **Placeholders:** `<value>` marks caller-supplied placeholders; `[TBD: ...]` marks unconfirmed specification details.

## Register a webhook

`POST /v2/webhooks`

Registers a webhook subscription for CinderPay events.

### Authentication and headers

- `[TBD: auth header format]`
- `[TBD: confirm required request headers, including Content-Type]`

### Request body

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `url` | `string` | Yes | — | Destination URL for webhook deliveries. `[TBD: confirm allowed schemes, max length, and validation rules]` |
| `events` | `array` of `string` | Yes | — | Event names to subscribe to. `[TBD: confirm valid event values, empty-array handling, and deduplication behavior]` |
| `secret` | `string` | No | `[TBD]` | Optional webhook secret. `[TBD: confirm purpose, whether one is generated when omitted, length/character rules, and whether it is masked or omitted on read]` |
| `active` | `boolean` | No | `[TBD]` | Optional active flag. `[TBD: confirm default when omitted and behavior when false]` |

- **Unknown or extra fields:** `[TBD: confirm whether additional fields are accepted and how unknown fields are handled]`

### Responses

| Status | Body | Description |
| --- | --- | --- |
| `[TBD: confirm success status code]` | `[TBD: confirm response payload fields]` | Webhook registered. |
| `[TBD: confirm error status codes]` | `[TBD: confirm error response schema]` | `[TBD: list exact error conditions and status mappings]` |

### Example

Not runnable until `[TBD]` values are confirmed. In the request body below, `secret` and `active` are optional; `true` illustrates the `boolean` type only and does not imply a default. JSON formatting is shown pending confirmation of the request media type.

Request:

```http
POST /v2/webhooks
Host: <base-url>
[TBD: auth header format]
[TBD: Content-Type header]

{
  "url": "<url>",
  "events": ["<event-name>"],
  "secret": "<secret>",
  "active": true
}
```

Response:

```text
HTTP/1.1 [TBD: status code]
[TBD: response headers]

[TBD: response payload fields]
```

## Fetch a webhook

`GET /v2/webhooks/{id}`

Fetches a single webhook by identifier.

### Authentication and headers

- `[TBD: auth header format]`
- `[TBD: confirm any additional required request headers]`

### Path parameters

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `id` | `[TBD]` | Yes | — | Identifier of the webhook to fetch. `[TBD: confirm type, format, and validation rules]` |

### Query parameters

`[TBD: confirm whether any query parameters are supported]`

### Responses

| Status | Body | Description |
| --- | --- | --- |
| `[TBD: confirm success status code]` | `[TBD: confirm response payload fields]` | Returns the matching webhook. `[TBD: confirm whether secret is returned, masked, or omitted]` |
| `[TBD: confirm error status codes]` | `[TBD: confirm error response schema]` | `[TBD: list exact error conditions and status mappings]` |

### Example

Not runnable until `[TBD]` values are confirmed.

Request:

```http
GET /v2/webhooks/<id>
Host: <base-url>
[TBD: auth header format]
```

Response:

```text
HTTP/1.1 [TBD: status code]
[TBD: response headers]

[TBD: response payload fields]
```

## Delivery behavior

| Setting | Specification |
| --- | --- |
| Request timeout | `[TBD: confirm timeout duration, unit, and whether connect and total timeouts differ]` |
| Delivery success criteria | `[TBD: confirm which receiver response status codes count as delivered]` |
| Retry policy | `[TBD: confirm whether failed deliveries are retried; if so, specify triggers, maximum attempts or window, and spacing between attempts]` |
| Delivery verification | `[TBD: confirm how secret is used during delivery (if at all), including any verification header and algorithm]` |
| Repeated failure handling | `[TBD: confirm what happens after repeated delivery failures]` |
| Ordering and duplicates | `[TBD: confirm delivery ordering guarantees and whether duplicate deliveries can occur]` |

## Engineering confirmation checklist

Before publishing, confirm and fill in:

- **Base URL and headers:** Base URL (and environment-specific hosts), auth header name and format, required scopes/permissions, request media type (`Content-Type`), and any versioning, idempotency, or standard response headers.
- **Request contract and validation:** Type and format of `{id}`; `url` validation rules; valid `events` values, empty-array handling, and deduplication; defaults and omission behavior for `secret` and `active`; unknown-field handling; any query parameters on `GET /v2/webhooks/{id}`.
- **Responses and status codes:** Exact success and error HTTP status codes for both endpoints; response payload schema (field names, types, nullability, and `secret` handling on `POST` and `GET`); error response schema and exact error conditions.
- **Delivery policy:** Request timeout (with unit), delivery success criteria, retry policy, `secret` usage during delivery, repeated-failure behavior, and ordering/duplicate-delivery guarantees.
- **Scope check:** Confirm whether other webhook lifecycle endpoints (list, update, delete, secret rotation) are separate from this release or should be documented alongside these two.
