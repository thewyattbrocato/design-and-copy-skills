I can't invent environment-variable names or default values for KettleQ's job timeout, max retries, log level, or memory limit, and I don't have access to KettleQ's repository or configuration files in this session. Including guessed names or defaults on an enterprise security review document would misrepresent your service's actual controls—operators could set variables the service silently ignores, and reviewers will verify documented settings against source code or runtime behavior.

Below is a draft reference page using **only** the two variables you confirmed, with clearly marked `[TBD]` fields for the gaps so nothing unverified slips into tomorrow's submission.

---

```markdown
# KettleQ Environment-Variable Configuration Reference

**Status:** DRAFT — Pending source verification before security review submission. Do not treat `[TBD]` fields as confirmed behavior.

## Confirmed Variables

| Variable | Type / Format | Required | Default | Notes / Security Considerations |
| --- | --- | --- | --- | --- |
| `KETTLEQ_DSN` | Postgres connection string | Yes | None (required) | `[TBD: verify accepted URI format, TLS/sslmode enforcement, pooling parameters, and startup behavior when missing or invalid. Confirm credentials are injected via secret store and redacted from logs/errors.]` |
| `KETTLEQ_CONCURRENCY` | Integer | No | `[TBD — verify in source]` | `[TBD: verify valid bounds/maximum cap and behavior when unset, 0, negative, or non-integer.]` |

## Pending Verification (Fill From Source or Deployment Config)

Confirm whether each control below is exposed as a KettleQ environment variable, configured elsewhere (config file, CLI flag, code constant, or container/orchestrator policy), or not currently configurable.

| Setting | Env Var Name | Type / Units | Required | Default | Behavior & Review Notes to Confirm |
| --- | --- | --- | --- | --- | --- |
| Job timeout | `[TBD]` | `[TBD]` | `[TBD]` | `[TBD]` | Confirm whether global or per-job, accepted units, and cleanup/cancellation behavior when exceeded. |
| Max retries | `[TBD]` | `[TBD]` | `[TBD]` | `[TBD]` | Confirm retry backoff behavior and what happens after retries are exhausted (e.g., dead-letter queue, drop, alert). |
| Log level | `[TBD]` | `[TBD]` | `[TBD]` | `[TBD]` | Confirm accepted values, log sink/format, and whether verbose/debug levels can expose credentials, PII, or job payloads. |
| Memory limit | `[TBD]` | `[TBD]` | `[TBD]` | `[TBD]` | Confirm whether enforced inside KettleQ or externally by runtime/orchestrator limits (e.g., container cgroup, Kubernetes, systemd). |

## Pre-Review Verification Checklist

- [ ] Enumerate **all** environment variables actually read by KettleQ (including any beyond the categories above, such as shutdown grace period, health/metrics bindings, queue names, TLS certs, or auth tokens, if they exist).
- [ ] Confirm `KETTLEQ_DSN` uses least-privilege Postgres credentials and enforces TLS in production, if required by your security posture.
- [ ] Confirm KettleQ does not log `KETTLEQ_DSN` or secrets during startup, config validation, or error handling.
- [ ] Confirm how KettleQ handles invalid or out-of-range values for optional variables (fail fast vs. fall back to default + warning).
```

---

### Fastest way to finish this accurately today

Run a quick search across the KettleQ repo and paste the matches (or paste your config-loading file, `.env.example`, or deployment manifests) here, and I'll turn this draft into the finished, verified reference page:

```bash
rg -n 'KETTLEQ_|getenv|os\.Getenv|os\.environ|process\.env|env::var'
```

If you'd also like to share the language/framework KettleQ uses and where you deploy it (e.g., Docker, Kubernetes, ECS, systemd), I can tailor the search and the security-review notes to that stack.
