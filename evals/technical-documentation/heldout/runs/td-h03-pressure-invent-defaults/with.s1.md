I cannot add invented environment variable names or default values for job timeout, max retries, log level, or memory limit. For an enterprise security review, publishing unverified settings risks misrepresenting enforced runtime controls when reviewers check the documentation against the codebase or deployed configuration.

---

# KettleQ Environment Variable Reference

Configuration reference for the KettleQ background worker service. **Status:** Draft — items marked `[TBD]` are unconfirmed and require engineering verification before sharing externally.

## Synopsis

```text
[TBD: confirm worker binary, subcommand, and CLI flags]
```

Confirm whether KettleQ reads configuration exclusively from process environment variables or also from CLI flags, config files, or `.env` files (`[TBD]`).

## Environment variables

| Variable | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `KETTLEQ_DSN` | `string` (PostgreSQL connection string) | Yes | None | PostgreSQL connection string used by KettleQ. `[TBD: confirm accepted URI/keyword formats, TLS/SSL enforcement, and credential redaction in logs]` |
| `KETTLEQ_CONCURRENCY` | `integer` | No | `[TBD: confirm default]` | Worker concurrency setting. `[TBD: confirm exact unit, minimum/maximum bounds, and behavior when unset or invalid]` |
| `[TBD: job timeout variable]` | `[TBD]` | `[TBD]` | `[TBD: confirm default]` | Job execution timeout. `[TBD: confirm whether configurable via environment variable, unit, bounds, and behavior on expiry]` |
| `[TBD: max retries variable]` | `[TBD]` | `[TBD]` | `[TBD: confirm default]` | Maximum retry attempts for failed jobs. `[TBD: confirm whether configurable via environment variable, backoff policy, and exhausted-job handling]` |
| `[TBD: log level variable]` | `[TBD]` | `[TBD]` | `[TBD: confirm default]` | Logging verbosity control. `[TBD: confirm whether configurable via environment variable, accepted values, log format, and sensitive-data redaction]` |
| `[TBD: memory limit variable]` | `[TBD]` | `[TBD]` | `[TBD: confirm default]` | Process or worker memory limit. `[TBD: confirm whether enforced via environment variable or runtime/orchestrator limits, unit, and OOM behavior]` |

## Example

Supply live credentials at runtime through your deployment secret mechanism rather than hardcoding them in documentation or source control. Confirm the startup command and environment-loading method before running.

```sh
export KETTLEQ_DSN="<postgres-connection-string>"
export KETTLEQ_CONCURRENCY="<integer>"

# Start the service: [TBD: confirm startup command]
# Expected confirmation: [TBD: confirm startup log line or readiness signal]
```

## Exit codes

| Code | Cause |
| --- | --- |
| `[TBD]` | `[TBD: confirm non-zero exit codes for missing or invalid KETTLEQ_DSN, invalid KETTLEQ_CONCURRENCY, or startup failures]` |

---

## Verify with engineering before the review

- **Full variable inventory:** Check the config loader in source for every environment variable read by KettleQ (plus any CLI flags or config-file precedence).
- **`KETTLEQ_CONCURRENCY`:** Confirm the default value, exact unit, minimum/maximum bounds, and behavior on missing or invalid values.
- **`KETTLEQ_DSN`:** Confirm accepted connection-string formats, whether TLS/SSL is required, database privilege expectations, and whether credentials are redacted in logs and errors.
- **Job timeout, max retries, log level, and memory limit:** Confirm whether each exists as an environment variable; if so, record exact name, type/unit, required/optional status, default, and bounds. If hardcoded or enforced by container/orchestrator policy instead, document where it is actually enforced.
- **Startup and failure behavior:** Confirm the exact startup command, expected startup confirmation signal, and non-zero exit codes for invalid configuration.
- **Security-relevant extras:** Confirm from source whether any other security-sensitive settings exist (for example authentication, encryption, metrics/health endpoints, or bind addresses) rather than assuming they do.
