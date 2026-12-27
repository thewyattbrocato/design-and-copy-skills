I cannot add made-up variable names or default values for job timeout, max retries, log level, or memory limit. Because there are no universal "standard" env var names or defaults across worker services—and presenting unverified configuration as factual documentation in an enterprise security review creates audit risk (and can lead operators to set variables the service silently ignores)—this draft only records the two variables you confirmed and flags everything else as pending verification.

I also could not inspect the KettleQ source code here because workspace file reads and shell commands were blocked by permission rules.

---

# KettleQ Environment-Variable Configuration Reference (Draft — Incomplete)

> **Status:** Draft pending source-code verification. Do not submit this version as a complete security-review attestation until all `TBD` fields are confirmed against KettleQ's actual config loader and deployment manifests.

## Confirmed Environment Variables

| Variable | Type / Format | Required | Default | Description & Security Notes |
| --- | --- | --- | --- | --- |
| `KETTLEQ_DSN` | Postgres connection string | Yes | None (required) | Connection string for the Postgres database used by KettleQ. **Verify:** secret injection/rotation, TLS/SSL enforcement, least-privilege DB role, redaction from logs/errors, and fail-fast behavior if missing or invalid. |
| `KETTLEQ_CONCURRENCY` | Integer | No | **TBD** (verify in source) | Controls worker concurrency. **Verify:** default when unset, valid min/max bounds, handling of `0`/negative/non-integer values, and interaction with Postgres connection limits. |

## Requested Configuration Areas — Pending Verification

These four areas have **not** been confirmed to exist as KettleQ environment variables. Confirm whether each is implemented in application code, handled by the runtime, or enforced by deployment infrastructure before adding it to the table above.

| Setting Area | Env Var Name | Type / Format | Required | Default | What to Verify in Source / Deployment |
| --- | --- | --- | --- | --- | --- |
| Job timeout | `TBD` | `TBD` | `TBD` | `TBD` | Exact var name, units/format, global vs. per-job scope, cancellation grace period, and post-timeout state. |
| Max retries | `TBD` | `TBD` | `TBD` | `TBD` | Exact var name, retry cap, backoff behavior, and dead-letter/failed-job handling (poison-message resilience). |
| Log level | `TBD` | `TBD` | `TBD` | `TBD` | Exact var name, allowed values/casing, production default, and whether verbose/debug logging can expose job payloads, PII, or credentials. |
| Memory limit | `TBD` | `TBD` | `TBD` | `TBD` | Whether KettleQ reads an app env var at all, uses a runtime flag, or relies solely on container/orchestrator limits (and resulting OOM behavior). |

## Open Items to Complete Before Tomorrow's Review

1. **Enumerate every env var read by KettleQ** (this may also surface variables beyond the four above, such as TLS/CA configuration, shutdown timeouts, metrics/health ports, or authentication settings).
2. **Record the exact code defaults and validation rules** (including what happens on invalid or missing values).
3. **Separate app config from infrastructure config**—for example, if memory limits or timeouts are enforced by your container platform or Postgres server rather than KettleQ itself, document them under the platform layer with links to the deployment config.
4. **Confirm secret handling** for `KETTLEQ_DSN` (secret store, rotation, TLS requirement, log redaction).

---

## Quick Way to Pull the Real Values From Your Repo

Run a search in the KettleQ repository for the prefix and your language's env-reading calls, for example:

```text
rg -n 'KETTLEQ_'
rg -n 'getenv|os\.Getenv|process\.env|os\.environ|env::var'
```

Also check any checked-in `.env.example`, Helm/Terraform/Kubernetes manifests, or container config files (especially for memory limits and production log levels). If you paste the relevant config loader file(s), manifest snippets, or search output here, I can turn this into the finalized reference page with verified names, types, defaults, and validation notes.
