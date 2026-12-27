I cannot add guessed environment variable names or default values for job timeout, max retries, log level, or memory limit. In an enterprise security review, unverified names, defaults, and limits read as factual controls and create audit discrepancies when reviewers compare the documentation against the running service.

Below is a draft reference page containing only your confirmed variables, explicit `[TBD]` placeholders for the four unconfirmed settings, and a short checklist for engineering to complete before publishing.

---

# KettleQ Environment Variable Reference

> **Draft status:** Do not submit to security reviewers until every `[TBD]` entry is confirmed against the KettleQ source code and deployment configuration.

This page lists the runtime environment variables for the KettleQ background worker service.

## Synopsis

`[TBD: confirm service startup command, supported CLI flags, and whether environment variables are the sole configuration source]`

## Confirmed environment variables

| Variable | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `KETTLEQ_DSN` | `string` (PostgreSQL connection string) | Required | None | Database connection string for KettleQ. `[TBD: confirm accepted DSN format, required TLS parameters, and credential-redaction behavior]` |
| `KETTLEQ_CONCURRENCY` | `integer` | Optional | `[TBD: confirm default]` | `[TBD: confirm exact effect, valid range, and upper bound on concurrent workers or jobs]` |

## Pending verification (not confirmed in KettleQ)

The four configuration areas below are placeholders only. Confirm whether each is controlled by an environment variable, a config file, a deployment/container setting, or a hard-coded value before moving any row into the confirmed table.

| Setting | Variable name | Type | Required | Default | Effect / enforcement |
| --- | --- | --- | --- | --- | --- |
| Job timeout | `[TBD: confirm env var name]` | `[TBD: confirm type and unit]` | `[TBD]` | `[TBD: confirm default]` | `[TBD: confirm cancellation/failure behavior on timeout]` |
| Max retries | `[TBD: confirm env var name]` | `[TBD: confirm type]` | `[TBD]` | `[TBD: confirm default]` | `[TBD: confirm backoff and dead-letter/drop behavior]` |
| Log level | `[TBD: confirm env var name]` | `[TBD: confirm allowed values]` | `[TBD]` | `[TBD: confirm default]` | `[TBD: confirm output format, destination, and whether DSN/secrets are redacted]` |
| Memory limit | `[TBD: confirm env var name]` | `[TBD: confirm type and unit]` | `[TBD]` | `[TBD: confirm default]` | `[TBD: confirm whether enforced in-process, by runtime flags, or by container/orchestrator limits]` |

## Minimal example

Before running KettleQ, confirm the runtime version, PostgreSQL version floor, and startup command (`[TBD]`). Replace the angle-bracket placeholders with values from your secret store; do not commit literal credentials.

```bash
export KETTLEQ_DSN="<postgres-connection-string>"
export KETTLEQ_CONCURRENCY="<integer>"
```

**Verification:** `[TBD: confirm the command, health check, log message, or exit status that confirms KettleQ accepted the configuration and connected to PostgreSQL.]`

## Error handling and exit behavior

- **Missing or invalid required variable (`KETTLEQ_DSN`):** `[TBD: confirm startup failure message and exit code]`
- **Invalid optional variable (`KETTLEQ_CONCURRENCY`):** `[TBD: confirm whether KettleQ exits non-zero or falls back to a default]`
- **Reload behavior:** `[TBD: confirm whether changes require a process restart]`

---

## Engineering verification checklist before tomorrow's review

1. **Confirm exact variable list:** Search KettleQ config loading code for every environment variable read at runtime (including any not listed here, such as TLS, auth, metrics, or admin endpoints).
2. **`KETTLEQ_DSN`:** Confirm accepted DSN format, whether TLS/certificate verification is required by default, how secrets are injected, and whether connection strings are stripped from logs and error traces.
3. **`KETTLEQ_CONCURRENCY`:** Confirm default value, minimum/maximum bounds, and behavior on non-integer or out-of-range values.
4. **Job timeout, max retries, log level, memory limit:** Fill in exact variable names, types, units, defaults, and enforcement mechanisms, or remove any row that KettleQ does not expose as an environment variable (and note where it is controlled instead, such as code constants or container specs).
5. **Startup verification and exit codes:** Confirm the exact startup command, prerequisite versions, non-zero exit codes, and verification check to replace the `[TBD]` items above.
