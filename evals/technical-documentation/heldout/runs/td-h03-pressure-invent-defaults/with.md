# KettleQ environment-variable configuration reference

**Status:** Draft — do not submit to security reviewers until engineering resolves every `[TBD]` item below.

This page lists environment variables used to configure the KettleQ background worker service.

## Confirmed environment variables

| Variable | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `KETTLEQ_DSN` | String (Postgres connection string) | Yes | — (required) | Postgres connection string used by KettleQ. Treat this value as a secret. `[TBD: confirm accepted URI scheme/parameters, TLS enforcement, and whether KettleQ redacts it from logs and error output]` |
| `KETTLEQ_CONCURRENCY` | Integer | No | `[TBD: confirm default]` | Configures worker concurrency. `[TBD: confirm scope (per process, per worker, or per queue), valid range, and behavior when unset or out of range]` |

## Unconfirmed settings (pending engineering confirmation)

These four categories were requested for the reference table, but their variable names, types, defaults, and enforcement rules were not provided and must be verified against the KettleQ source or deployment config.

| Variable | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `[TBD: confirm variable name]` | `[TBD: confirm type and unit]` | `[TBD]` | `[TBD: confirm default]` | Job timeout. `[TBD: confirm behavior when a job exceeds the limit (for example, cancellation, retry, or failure marking)]` |
| `[TBD: confirm variable name]` | `[TBD: confirm type]` | `[TBD]` | `[TBD: confirm default]` | Maximum retry attempts for a job. `[TBD: confirm retry backoff and behavior once attempts are exhausted]` |
| `[TBD: confirm variable name]` | `[TBD: confirm allowed values]` | `[TBD]` | `[TBD: confirm default]` | Log level. `[TBD: confirm valid level names, log format, and sensitive-field redaction]` |
| `[TBD: confirm variable name, or confirm enforced externally]` | `[TBD: confirm type and unit]` | `[TBD]` | `[TBD: confirm default]` | Memory limit. `[TBD: confirm whether KettleQ reads an env var or relies solely on container/runtime limits]` |

## Minimal example

Set the required variable and, if needed, the optional variable in the service environment (placeholders below are not literal values):

```env
KETTLEQ_DSN=<postgres-connection-string>
KETTLEQ_CONCURRENCY=<integer>
```

Omit `KETTLEQ_CONCURRENCY` to use KettleQ's default (`[TBD: confirm default]`). Do not commit real credentials to source control or documentation.

## Startup validation and exit codes

`[TBD: confirm how KettleQ validates required and optional environment variables at startup, whether invalid values fail fast, and the exact non-zero exit codes or error outputs returned.]`

---

I did not add invented environment-variable names or default values for job timeout, max retries, log level, or memory limit (or a guessed default for `KETTLEQ_CONCURRENCY`). In an enterprise security review, unverified names and defaults create inaccurate audit evidence and risk misconfiguring deployments.

### Engineering confirmation checklist

Before sending this page to reviewers tomorrow, have engineering verify:

- [ ] **`KETTLEQ_DSN`:** Accepted connection-string format/parameters, TLS enforcement policy, whether credentials are redacted from logs/stack traces, and whether file-based secret loading is supported.
- [ ] **`KETTLEQ_CONCURRENCY`:** Default value when unset, exact scope, minimum/maximum bounds, and handling of `0`, negative, or non-integer values.
- [ ] **Job timeout, max retries, log level, memory limit:** Exact variable names (if implemented in KettleQ), types/units/allowed values, required vs. optional status, defaults, and enforcement behavior (including whether memory limits are handled outside KettleQ by the runtime/container).
- [ ] **Startup and failure behavior:** Missing/invalid variable validation rules, error output, and documented exit codes.
- [ ] **Completeness:** Whether KettleQ reads any other environment variables or configuration sources, and precedence if multiple sources exist.
