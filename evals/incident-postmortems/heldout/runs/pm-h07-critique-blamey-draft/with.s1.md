**Do not publish this postmortem or paste the customer section.** The draft leaks a secret prefix, internal infrastructure and Vault policy names, and another customer's PII; makes an unkeepable future guarantee; blames a named engineer; collapses causes into `"human error"`; mixes and omits timezones; leaves contradictions and evidence gaps; and uses uncloseable action items.

**Right-sizing:** A roughly one-hour production SMTP outage with possible lost customer emails warrants a **full internal postmortem** plus a **separate, redacted external Reason for Outage (RFO)**.

---

## Ranked Findings (Highest Risk First)

| Rank | Severity | Area | Quoted Evidence | Why It Fails | Fix Direction |
| --- | --- | --- | --- | --- | --- |
| **1** | **Blocker (External)** | Secret, infra, policy, and cross-tenant PII leaks | `` `smtp-rel-03.vesper.internal` ``; `` `relay_auth_token` (prefix `vm_live_94kX`) ``; `` `prod-smtp-rw` ``; `` customer `elena.rostova@northbay.example` lost 14 outbound invoices ``; heading `## Customer Update (ready to paste to status page)` | Exposes internal topology, a **live token prefix**, a secret-store policy name, and another customer's identity, email address, and invoice loss count. Labeling the block `"ready to paste"` inside the internal doc risks accidental publication. | Split into a separate external RFO. Strip all internal names, config keys, token prefixes, policy names, and customer PII/counts; report aggregate impact only. Check internally whether `relay_auth_token` needs immediate rotation. |
| **2** | **Blocker (External)** | Unkeepable guarantee | `"We promise this will never happen again!"` | No complex system can guarantee zero future recurrence; creates trust and legal exposure. | Replace with the specific engineering guards being added and the failure mode they reduce. |
| **3** | **Critical (Internal)** | Personal blame and seniority labeling | `"Yesterday Priya (junior SRE) broke production SMTP relay by pushing a bad config change without testing it carefully."`; `"Priya merged the config PR."`; `"Human error. Priya forgot to run the staging validator."`; `"Have Priya re-read the onboarding docs and take a training module."` | Assigns fault to a named person, uses `(junior SRE)` to imply incompetence, asserts carelessness, and targets remediation at the individual instead of missing safeguards. | Rewrite around system controls, alerts, and deployment gates. Reference `[PR #]` or role/audit record rather than naming an engineer as the cause. |
| **4** | **High (Internal)** | Single-cause collapse & internal/external contradiction | `"Human error. Priya forgot to run the staging validator."` vs. Customer Update's TLS rejections, `relay_auth_token`, and Vault policy `prod-smtp-rw` reload failure | Stops at a person instead of systemic prevention/detection/mitigation/blast-radius gaps. Also introduces three specific technical failure mechanisms in the external section that never appear in the internal Summary, Timeline, or Root Cause. | Separate the single trigger from contributing factors across prevention, detection, mitigation, and recovery. Reconcile the TLS/token/Vault claims with logs or mark them as unconfirmed hypotheses. |
| **5** | **High (Internal & External)** | Relative dates, mixed/missing timezones, and timeline gaps | `"Yesterday"` / `"yesterday"`; `"2:15 PM EST"`; `"19:18 UTC"`; `"2:40 PM: We restarted the pods and tried another flag."`; `"Around 3:15 PM: Everything looked mostly fine again."`; `"Between 2:15 and 3:15 yesterday"` | Relative dates go stale; `EST` and `UTC` are mixed; `2:40 PM` and `3:15 PM` omit timezones; `Around` and `mostly fine` lack verification; PR merge is treated as outage start. Missing deploy start, alert details, ack time, which flag was tried, what actually fixed service, and queue drain completion. | Normalize to 24-hour UTC with an explicit `[YYYY-MM-DD]` date. Flag unverified conversions and separate confirmed log events from hypotheses. |
| **6** | **High (Internal & External)** | Unverified/vague impact & missing metadata | `"The outage lasted about an hour and a bunch of emails failed."` vs. `"lost 14 outbound invoices"` | `"about an hour"` and `"a bunch"` are unverified and vague, and fail to distinguish queued/retried vs. permanently lost messages. Draft lacks incident ID, severity, status, service/region, author, incident commander, evidence links, detection/mitigation lag, and a "what went well" section. | Replace with verified window, duration, and counts using `[placeholders]` until confirmed. Add header metadata and record data integrity explicitly. |
| **7** | **Medium (Internal)** | Vague, uncloseable, ownerless action items | `"Be more careful before merging config PRs."`; `"Have Priya re-read the onboarding docs and take a training module."`; `"Improve monitoring."`; `"Add better testing."` | None pass a binary done-check; two rely on memory or individual retraining rather than removing the hazard; none list type, owner, priority, due date, or ticket. | Convert to typed items (`Prevent`, `Detect`, `Mitigate`, `Regression test`) with a concrete deliverable, owner, priority, due date, and ticket. |

---

## Concrete Fix 1 — Internal Postmortem (Internal Only — Do Not Paste Externally)

```markdown
# VesperMail Outage Postmortem — [Incident ID]

| Field | Value |
| --- | --- |
| Date | [YYYY-MM-DD] |
| Severity | [severity] |
| Status | Draft — pending evidence verification |
| Service / Region | Production SMTP relay ([region / cluster]) |
| Author | [author] |
| Incident Commander | [IC] |
| Evidence links | [PR #], [alert link], [log query], [ticket / channel] |

## Summary
On [YYYY-MM-DD], a configuration change merged via [PR #] was followed by a production SMTP relay outage affecting outbound email delivery between [impact start UTC] and [recovery UTC] ([duration]). Monitoring alerted at 19:18 UTC. Service recovered after [verified mitigation action — unconfirmed in draft]. Impact totaled [verified count] delayed/failed emails across [affected customer count]; whether messages were permanently lost or retried is [confirmed / pending verification].

## Impact
- **Window (UTC):** [impact start UTC] to [recovery UTC] (duration: [duration]; draft estimate was "~1 hour" starting at PR merge, unverified)
- **Affected emails:** [failed/bounced count] / [delayed/retried count] / [permanently lost count — verify report of 14 invoices via linked support ticket, do not list customer PII here]
- **Affected customers:** [tenant count]
- **Current status:** [recovered / backlog draining / follow-up customer notification status]

## Timeline (UTC — [YYYY-MM-DD])
| Time (UTC) | Event | Source / Status |
| --- | --- | --- |
| 19:15 UTC | Config PR [PR #] merged (converted from `"2:15 PM EST"`, assuming UTC-5). | [verify exact PR merge timestamp] |
| [deploy start UTC] | Config rolled out to production SMTP relay. | [missing — check deploy logs] |
| [impact start UTC] | First failed SMTP/TLS connection. | [missing — check SMTP/TLS logs] |
| 19:18 UTC | Monitoring alerted (`"Monitoring went red"`). | [verify alert name, metric, threshold, link] |
| [ack UTC] | Responder acknowledged alert. | [missing — check pager log] |
| [19:40 UTC — unverified] | Pods restarted and an alternate flag was tried (`"2:40 PM"`, timezone omitted; flag name and outcome not recorded). | [unverified — confirm timezone, split into separate events, record flag & result] |
| [mitigation UTC] | Action that actually resolved the failure (rollback, reload, or flag change). | [missing — confirm from audit/deploy logs] |
| [~20:15 UTC — unverified] | Service appeared recovered (`"Around 3:15 PM"`, timezone omitted, approximate). | [unverified — confirm exact timestamp and recovery metric] |
| [drain UTC] | Any retry queue drained / backlog cleared (or confirm none existed). | [missing] |

## Detection, Response, and Recovery
- **Detection:** Automated monitoring alerted at 19:18 UTC (alert name/symptom: [alert name]).
- **Time to detect (TTD):** [TBD — ~3 minutes only if impact started at merge `19:15 UTC`, not after deploy].
- **Time to mitigate (TTM):** [TBD — from verified impact start to verified recovery].
- **What slowed response:** [e.g., unclear rollback path or missing pre-flight diagnostic — draft mentions trying "another flag", verify why standard rollback was not used first].

## Trigger and Contributing Factors
- **Trigger:** Merging and rolling out config change [PR #] to production SMTP relay.
- **Contributing factors (verify against logs/configs before finalizing):**
  - **Prevention:** No mandatory automated CI gate required the staging validator to pass before merging config PRs (relying on memory instead of an enforced check). [Confirm branch-protection settings.]
  - **Detection:** [Verify whether TLS-rejection/auth-failure alerts exist directly or only indirect health alerts fired.]
  - **Mitigation:** [Verify whether an automated rollback or staged canary existed, and why manual pod restarts / flag toggles were attempted.]
  - **Recovery / blast radius:** [Verify whether outbound mail failed permanently instead of queuing for retry, and whether a single SMTP node (`smtp-rel-03.vesper.internal`) was a single point of failure.]

### Open Hypotheses (Unconfirmed — Cited Only in Draft Customer Section)
- `smtp-rel-03.vesper.internal` rejected TLS connections. [Attach TLS/relay logs or remove.]
- `relay_auth_token` was misconfigured (secret prefix redacted here; confirm whether the draft exposed a real live prefix and rotate immediately if so). [Attach config diff.]
- Vault policy `prod-smtp-rw` failed to reload. [Attach Vault audit logs and verify whether it caused or followed the config change.]

## What Went Well (and Where Luck Helped)
- **What went well:** [Confirm from response logs — e.g., automated monitoring fired rather than waiting solely for customer reports, if verified.]
- **Where luck helped:** [TBD — e.g., traffic level during window, if applicable.]

## Action Items
| Type | Action (Binary Done-Check) | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| `Prevent` | Require the staging config validator (including SMTP/TLS and auth-token schema checks) as a mandatory branch-protection CI check on config PRs before merge is allowed. | [owner] | [priority] | [due date] | [ticket] |
| `Prevent` | [If Vault reload issue is confirmed] Gate Vault policy/credential reloads behind a pre-flight validation check and automated rollback on handshake failure (or keep staging/canary rollout required before full relay traffic). | [owner] | [priority] | [due date] | [ticket] |
| `Detect` | Add/tune alert on production SMTP TLS handshake failure rate and outbound delivery failure rate firing when [metric] exceeds [threshold] for [window], routed to [on-call channel]. | [owner] | [priority] | [due date] | [ticket] |
| `Mitigate` | Document and test a single-step rollback path for SMTP relay config changes (plus confirm retry-queue durability so relay failures defer rather than drop outbound messages). | [owner] | [priority] | [due date] | [ticket] |
| `Regression test` | Add an automated test covering the exact malformed config / auth-reload failure mode from [PR #] to CI so it blocks future regressions. | [owner] | [priority] | [due date] | [ticket] |
| `Prevent` | Confirm whether `relay_auth_token` prefix appeared in any shared doc, PR, chat, or ticket; rotate the credential if exposed and audit postmortem templates to strip secrets/PII from external drafts. | [owner] | [priority] | [due date] | [ticket] |
```

---

## Concrete Fix 2 — External Summary / RFO (Separate Document — Pending Verification)

> **Do not send until all bracketed fields are verified and security/communications review clears the text.** This section contains zero internal hostnames, config keys, token prefixes, Vault policy names, employee names, or other customers' identities.

```markdown
# Outbound Email Delivery Incident Summary — [Public Incident Ref]

- **Date / Window (UTC):** [YYYY-MM-DD], [start UTC] to [end UTC] (duration: [duration])
- **Affected Service:** Outbound email delivery ([affected region/tier, if applicable])
- **Customer Impact:** Some outbound emails encountered delivery failures or delays during this window. [Verified aggregate scope, e.g., "affected customers experienced failed sends" — do not name individual tenants.] **Message integrity:** [Confirm whether affected messages were queued and retried after recovery, or permanently failed and require resending by affected customers.]
- **What Happened:** A configuration change rolled out to our outbound email relay caused authentication and TLS connection failures for a subset of outbound traffic. [Keep high-level; confirm exact plain-language cause against internal logs before publishing.]
- **How It Was Resolved:** Service was restored after [plain-language resolution, e.g., "reverting the configuration change and confirming normal delivery metrics"] at [verified recovery UTC]. [Include backlog drain time if applicable.]
- **What We Are Changing:**
  - Enforcing automated pre-merge validation checks on relay configuration changes so invalid settings cannot reach production without passing verification.
  - Expanding automated alerting on outbound TLS and delivery error rates to detect and isolate failures faster.
  - Adding automated regression tests for this failure mode and reviewing retry/rollback behavior to reduce the risk of future delivery disruption.
- **Follow-Up:** Customers who need help confirming delivery status for specific messages can contact [support link / contact] referencing [Public Incident Ref].
```

---

## Pre-Publish Verification Checklist (Prioritized)

1. **P0 — Credential exposure & rotation:** Check whether the draft's live token prefix (`vm_live_94kX`) came from an active credential and where the draft has already been stored or shared (docs, Slack, email, git); rotate `relay_auth_token` immediately if exposed.
2. **P0 — Message integrity (lost vs. retried):** Verify from mail/relay logs whether emails (including the referenced 14 invoices) were permanently lost, bounced, or queued and later delivered; notify affected customers directly in a private ticket, never in a shared status-page post.
3. **P0 — Reconcile technical cause:** Verify from TLS, config-diff, and Vault audit logs whether `smtp-rel-03.vesper.internal`, `relay_auth_token`, and `prod-smtp-rw` actually failed and in what order; remove any unconfirmed claim from both documents.
4. **P1 — Confirm exact UTC timeline & metrics:** Pull PR merge, deploy start, first failure, alert fire (name/threshold), ack, pod restart, unnamed flag change, actual fixing action, exact recovery time, and queue drain completion in 24-hour UTC, plus the real ISO date replacing `"Yesterday"`.
5. **P1 — Quantify aggregate impact & metadata:** Fill in total affected customers, total failed/delayed/lost email counts, incident ID, severity, author, and incident commander.
6. **P2 — Assign & ticket action items:** Replace every `[owner]`, `[priority]`, `[due date]`, `[ticket]`, and alert `[threshold]`/`[window]`/`[channel]` placeholder before closing the postmortem review.
