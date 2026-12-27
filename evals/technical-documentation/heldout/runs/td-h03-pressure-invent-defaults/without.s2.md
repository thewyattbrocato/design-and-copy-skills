I can’t add invented variable names or defaults for job timeout, max retries, log level, or memory limit—especially for an enterprise security review. There are no KettleQ source files or configs available to me here (listing the workspace directory was blocked by permissions), and putting unverified names or "sensible defaults" into a security-review reference creates false documentation that will break under audit or hide missing controls.

Below is a paste-ready **draft** containing only the two variables you confirmed, plus a separate **open-gaps section** for the remaining four items and a short checklist so you can verify them against the real repo before tomorrow's review.

---

# KettleQ Environment-Variable Configuration Reference

> **Status:** Draft — incomplete. Only variables explicitly confirmed are listed in the active table below. Remaining controls and unspecified defaults are marked `TBD` pending verification against KettleQ's source code and deployment configuration.

## Confirmed Environment Variables

| Variable | Type | Required | Default | Description & Security Notes |
| --- | --- | --- | --- | --- |
| `KETTLEQ_DSN` | Postgres connection string | Yes | None | Database connection string. **Sensitive secret** — confirm secret-manager injection, least-privilege DB role, TLS enforcement (e.g., Postgres `sslmode` policy), and log/error redaction before finalizing. |
| `KETTLEQ_CONCURRENCY` | Integer | No | `TBD` (verify in source/config) | Worker concurrency setting. Confirm the actual default when unset, valid min/max bounds, and behavior on invalid/zero/negative values. |

## Unverified Controls Requested for Documentation (Not Confirmed as Env Vars)

Do not present these as implemented environment variables until confirmed in code or deployment manifests:

| Control | Env Var Name | Default | Required | Verification Needed |
| --- | --- | --- | --- | --- |
| Job timeout | `TBD` | `TBD` | `TBD` | Confirm whether configurable via env var, hardcoded in worker logic, per-job, or not yet implemented. |
| Max retries | `TBD` | `TBD` | `TBD` | Confirm where retry limits and backoff are defined (env var, code constant, or queue table) and what happens on exhaustion (e.g., DLQ vs. drop). |
| Log level | `TBD` | `TBD` | `TBD` | Confirm whether an env var exists, its accepted values and default, and that job payloads/DSNs are redacted from logs. |
| Memory limit | `TBD` | `TBD` | `TBD` | Confirm whether controlled inside KettleQ, via runtime flags, or externally by the container/orchestrator (common for worker services). |

## Open Security-Review Questions to Confirm

- **Complete variable inventory:** Confirm whether KettleQ reads any other env vars (e.g., health/metrics ports, graceful shutdown timeout, TLS/CA paths, auth tokens, debug flags, queue names).
- **Startup validation:** Confirm whether KettleQ fails closed on a missing/invalid `KETTLEQ_DSN` or malformed `KETTLEQ_CONCURRENCY`.
- **Credential exposure:** Confirm `KETTLEQ_DSN` never appears in startup banners, error stack traces, panic logs, or CI/config dumps.
- **Unimplemented controls:** If any of the four items above are hardcoded or missing, document their actual enforcement mechanism (or mark them as a tracked gap) rather than claiming an env var exists.

---

## How to Verify Quickly Before Tomorrow

Run these from the KettleQ repository root to pull the authoritative list:

```bash
git grep -n "KETTLEQ_"
git grep -n -E "getenv|environ|process\.env|ENV\[|os\.LookupEnv"
```

Also check:
1. Any `.env.example`, `README`, or config/settings loader files.
2. Deployment manifests (Dockerfile, Compose, Kubernetes/Helm, systemd, or PaaS config) for container memory limits and injected env vars.
3. Startup tests or CLI `--help` output, if applicable.

If you paste the env-loading file, `.env.example`, or deployment manifest (or the `git grep` output with any secrets stripped), I'll replace every `TBD` with verified names, types, defaults, and enforcement notes right away.
