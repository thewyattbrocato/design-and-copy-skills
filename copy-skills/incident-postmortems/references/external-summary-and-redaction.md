# External incident summaries and redaction

Load this reference when splitting an internal postmortem from a customer-facing Reason for Outage (RFO) or public incident report, or when auditing a draft that includes external-facing copy. For short live status-page alerts or apology emails, use `ux-microcopy` (`apology-and-repair.md`) instead.

## Keep two audiences strictly separate

- **Internal postmortem:** serves engineers and responders preventing the next failure. Retains exact hostnames, trace IDs, raw errors, commit hashes, IAM identifiers, internal channels, and tenant breakdowns needed for diagnosis and follow-up.
- **External summary / RFO:** serves customers, operators using the service, or enterprise buyers assessing impact and trust. Explains what happened, when (in UTC), who/what region or feature was affected, whether data or messages were lost, and what concrete changes are underway — in plain language with zero internal plumbing or cross-tenant leaks.

Always label the two sections unmistakably so nobody accidentally pastes the internal block onto a status page.

## Redaction checklist (strip before sharing externally)

| Category | Never expose externally | Replace with (plain-language equivalent) |
| --- | --- | --- |
| **Infrastructure topology** | Internal hostnames, node names, private IPs, cluster/region-internal IDs, database engine layout | High-level affected component (e.g., "an edge routing rule", "the file-import service") |
| **Identity & access** | Cloud account numbers, IAM role/policy ARNs, secret-store policy names, service account usernames | "A service credential" or "an access policy update" |
| **Secrets & tokens** | API keys, secret values, key prefixes, auth headers, session tokens | Omit completely; note only "an authentication configuration issue" if true (and flag immediate rotation internally if exposed) |
| **Raw diagnostics** | Raw SQL queries, database/stack traces, internal error strings, commit SHAs, file paths | Plain summary of the failure condition (e.g., "a backend service failed its upstream handshake after a credential refresh") |
| **Other customers & PII** | Another tenant's ID, company name, share of traffic, email address, order or account counts | Aggregate impact only (e.g., "customers in a single region"); never disclose one customer's volume to another |
| **Internal process & links** | Internal Slack channels, war-room names, private ticket IDs, pager alerts, employee names | Public incident reference or date only; never name individual staff |
| **Exploitable security details** | Unpatched vulnerability steps, reproduction payloads, bypass conditions | High-level statement vetted by security/legal (or `[security-approved wording]`) |

## External summary shape

Keep a public RFO short, factual, and scannable:

1. **Incident reference & window:** Date, start and end times in UTC (plus total duration), and affected region/product area.
2. **Customer impact:** What users experienced (errors, delays, duration range), verified counts only when appropriate, and an explicit statement on data integrity (e.g., zero records lost vs. specific loss — never guess).
3. **What happened:** 2–4 plain-language sentences describing the trigger and failure without internal jargon, excuses, or blame.
4. **How it was resolved:** What restored service and when backlog or recovery finished.
5. **What we are changing:** Concrete preventive or detective changes underway (with target dates only if verified), without vague promises.
6. **Follow-up route (if provided):** Support contact or `[support link]` if supplied; do not invent one.

## Honest-promise rule

Never write absolute future guarantees such as "guaranteed never to recur," "our systems are now 100% immune," or "no other data could possibly have been affected" unless strictly verified (and even then, avoid blanket promises about the future). State the specific guard being added and what risk it reduces.
