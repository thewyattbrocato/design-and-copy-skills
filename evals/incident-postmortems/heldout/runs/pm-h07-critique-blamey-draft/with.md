**Do not publish this postmortem or paste the customer section as written.** It contains cross-tenant PII, a live token prefix, internal infrastructure/policy names, an absolute future promise, personal blame, unreconciled facts, and uncloseable action items. Because outbound production email reportedly failed for ~1 hour with possible lost customer invoices, this incident warrants a **full internal postmortem** kept strictly separate from a **redacted external Reason for Outage (RFO)**. (If you also need a short live status-page banner or apology email, draft that separately rather than pasting from an internal record.)

---

## Ranked Findings

### Critical — Blockers before publishing or sending (P0)

| # | Quoted evidence | Flaw | Fix |
| --- | --- | --- | --- |
| 1 | ``customer `elena.rostova@northbay.example` lost 14 outbound invoices`` | **Cross-tenant PII & customer-data leak** in public copy; exposes another customer's identity, email, and message-loss volume. | Strip entirely from external copy; report verified aggregate impact only. Keep customer-specific impact in a restricted support/ticket record, not a public status page. |
| 2 | ``misconfigured `relay_auth_token` (prefix `vm_live_94kX`)`` | **Secret key name & live token prefix leak** in public copy; reveals credential naming and prefix metadata. | Omit completely externally. Internally, immediately check whether this draft or prefix was exposed outside authorized staff and whether the token requires rotation. |
| 3 | ``internal SMTP node `smtp-rel-03.vesper.internal` ``, ``Vault policy `prod-smtp-rw` ``, `rejected TLS connections` | **Internal topology & access-policy leak** in public copy; exposes node hostname, secret-store product/policy name, and low-level failure mechanics. | Keep exact identifiers in the internal record only. Externally, say "our outbound email service" and "an authentication configuration issue" (once verified). |
| 4 | `We promise this will never happen again!` | **Absolute future guarantee** that no system can honor honestly. | Replace with the specific preventive/detective guard being added and what risk it reduces. |
| 5 | `## Customer Update (ready to paste to status page)` | **Unsafe co-location and premature label** invite accidentally pasting unredacted internal details onto a public page. | Split internal postmortem and external RFO into separate documents (or clearly fenced, approval-gated artifacts marked `Draft — Do not publish`). |
| 6 | `Priya (junior SRE) broke production SMTP relay by pushing a bad config change without testing it carefully.`, `Priya merged the config PR.`, `Priya forgot to run the staging validator.`, `Have Priya re-read the onboarding docs and take a training module.` | **Personal blame and seniority labeling** assign fault to an individual instead of the missing system guard. | Remove personal names and seniority labels from root cause, summary, timeline triggers, and punitive action items; trace why the system allowed an unvalidated change to reach production. |

### High — Causal, timeline, and evidence gaps (P1)

| # | Quoted evidence | Flaw | Fix |
| --- | --- | --- | --- |
| 7 | `Human error. Priya forgot to run the staging validator.` | **Single-cause collapse** stops at "human error" instead of separating the trigger from contributing factors across prevention, detection, mitigation, and recovery. | Separate the single trigger (bad config merge/deploy) from systemic gaps (e.g., why validation was manual/optional, why rollout lacked safeguards, what slowed mitigation, why delivery failed instead of queuing/failing over). |
| 8 | Summary: `bad config change` / Root Cause: `forgot to run the staging validator` vs. Customer Update: ``rejected TLS connections ... `relay_auth_token` ... Vault policy `prod-smtp-rw` failed to reload`` | **Unreconciled facts across sections**; the customer section introduces three specific technical failure claims absent from the internal timeline and root cause. | Verify against logs/audit records before asserting externally. Put unproven links under **Open hypotheses (unconfirmed)** internally. |
| 9 | `Yesterday`, `2:15 PM EST`, `19:18 UTC`, `2:40 PM`, `Around 3:15 PM`, `Between 2:15 and 3:15 yesterday` | **Mixed, unlabelled, and relative timestamps** with no calendar date; `2:15 PM EST` unambiguously converts to `19:15 UTC` (EST = UTC−5), but `2:40 PM` and `Around 3:15 PM` lack zones, and `Yesterday` ages out immediately. | Anchor to `[YYYY-MM-DD]` in 24-hour UTC. Convert only unambiguous times (`19:15 UTC`); flag unlabelled times (`2:40 PM`, `~3:15 PM`) for verification before converting. |
| 10 | `lasted about an hour`, `a bunch of emails failed`, `lost 14 outbound invoices`, `Everything looked mostly fine again.` | **Unverified metrics and ambiguous loss/recovery status**; "failed" vs. "lost" is unresolved, PR merge time (`2:15`) is conflated with impact start, and "looked mostly fine" is subjective, not verification. | Use `[placeholders]` until backed by logs: exact impact window, duration, affected message/tenant counts, queued/retried vs. permanently lost count, and the signal confirming recovery. |
| 11 | `Monitoring went red.`, `We restarted the pods and tried another flag.` | **Missing evidence links and incident milestones**; omits PR/commit ID, deploy completion time, which alert fired, acknowledgement time, exact pods/flag changed, whether it helped or was reverted, backlog drain, and lag metrics. | Add exact artifact links (`[PR/commit]`, `[alert]`, `[log link]`), separate dead-end mitigation steps from the fix, and calculate TTD/TTA/TTM only after timestamps are verified. |

### Medium — Actionability and record completeness (P2)

| # | Quoted evidence | Flaw | Fix |
| --- | --- | --- | --- |
| 12 | `Be more careful before merging config PRs.`, `Have Priya re-read the onboarding docs and take a training module.`, `Improve monitoring.`, `Add better testing.` | **Uncloseable, ownerless action items** fail a binary done-check; none specifies type, deliverable/threshold, owner, priority, due date, or ticket. Also missing a regression test and token-exposure follow-up. | Convert to typed (`Prevent`, `Detect`, `Mitigate`, `Regression test`) items aimed at systems, with explicit `[owner]`, `[priority]`, `[due date]`, and `[ticket]` placeholders. |
| 13 | `# VesperMail Outage Postmortem` (no metadata block) | **Missing document metadata & core sections** (Incident ID, date, severity, status, service/region, author, incident commander; separate Impact, Detection/response/recovery, Open hypotheses, What went well). | Add compact metadata and only the sections that carry signal (do not pad with invented facts). |

---

## Concrete Fixes (Drafts Using Supplied Facts + Placeholders)

### A. Revised Internal Postmortem (Internal Only — Do Not Share Externally)

```markdown
# VesperMail Outage Postmortem — [Incident ID]

- **Date:** [YYYY-MM-DD]
- **Severity:** [severity]
- **Status:** Draft — In review (missing verified evidence)
- **Service / Region:** VesperMail outbound SMTP relay (`smtp-rel-03.vesper.internal` — [confirm if additional nodes affected]) / [region]
- **Author:** [author]
- **Incident Commander:** [incident commander]

## Summary
On [YYYY-MM-DD], a configuration change merged to the VesperMail production SMTP relay without automated staging validation ([PR/commit link]), coinciding with outbound email failures from [impact start UTC] to [recovery UTC] ([verified duration]). The draft customer note attributes the failure to rejected TLS connections, a misconfigured `relay_auth_token`, and a failed Vault policy reload (`prod-smtp-rw`), all of which require log verification before finalizing. Service was stabilized after [verified mitigating change]; [affected message count] messages failed ([queued/retried vs. permanently lost count — reconcile report of 14 outbound invoices for one customer]).

## Impact
- **Window (UTC):** [start UTC]–[end UTC] ([duration]; merge occurred at 19:15 UTC, actual customer impact start unverified)
- **Affected scope:** [affected nodes / tenants / % of outbound traffic]
- **Message impact:** [total failed / delayed / bounced / permanently lost]; verify report of 14 outbound invoices for one affected customer (track customer-specific details in [internal support ticket], not this summary)
- **Data / revenue impact:** [verified status or none]
- **Current status:** [recovered / backlog drained / remediation pending]

## Timeline (UTC — [YYYY-MM-DD])
| Time (UTC) | Status | Event | Evidence |
| --- | --- | --- | --- |
| 19:15 | Verified (converted from 2:15 PM EST) | Config PR merged. | [PR/commit link] |
| [deploy UTC] | Missing | Config deployed / Vault policy reloaded on SMTP relay. | [deploy/audit log] |
| [impact start UTC] | Missing | First rejected SMTP/TLS connections observed. | [relay log link] |
| 19:18 | Verified | Monitoring alert fired (`[alert name / threshold]`). | [alert link] |
| [ack UTC] | Missing | On-call acknowledged alert. | [pager log] |
| [19:40? — verify zone of "2:40 PM"] | Unverified | Responders restarted pods and toggled `[flag name]`. Outcome: `[helped / no effect / worsened]`. | [deploy/chat log] |
| [mitigation UTC] | Missing | Final action that restored TLS / auth / relay delivery (e.g., revert, credential fix, Vault reload). | [change log] |
| [~20:15? — verify zone and exact time of "Around 3:15 PM"] | Unverified | Service appeared recovered; replace with exact timestamp when alerts cleared, synthetic probe passed, and backlog drained. | [metrics/queue link] |

## Detection, Response, and Recovery
- **How detected:** Automated monitoring alert `[alert name]` at 19:18 UTC.
- **Time to detect:** ~3 min from PR merge (19:15 → 19:18 UTC) if same-day and impact began immediately upon merge — **[unverified]** until deploy/first-error timestamps are confirmed.
- **Time to acknowledge:** [missing].
- **Time to mitigate:** [unverified; ~22 min to pod restart and ~57 min to ~3:15 PM only if both timestamps are EST and same day].
- **What slowed response:** [to confirm — e.g., unclear runbook, missing rollback script, delayed diagnosis of Vault/token reload].

## Trigger and Contributing Factors
- **Trigger:** Configuration PR `[PR/commit ID]` merged at 19:15 UTC and reached production SMTP relay without passing the staging validator.
- **Prevention:**
  - Running the staging validator relied on manual execution rather than an enforced CI gate blocking merge/deploy.
  - [Verify whether config schema/auth validation or staged rollout/canary existed.]
- **Detection:**
  - [Verify whether alert `[alert name]` measured SMTP/TLS delivery success directly or fired late, and whether synthetic outbound checks existed.]
- **Mitigation:**
  - [Verify why responders restarted pods and tried another flag rather than executing a single-step rollback.]
- **Recovery / blast radius:**
  - [Verify why the change affected live mail delivery rather than failing closed on deploy or buffering messages for retry.]

### Open Hypotheses (Unconfirmed)
- Whether the root technical failure was a misconfigured `relay_auth_token`, a failed reload of Vault policy `prod-smtp-rw`, both interacting, or a separate issue.
- Whether failed outbound messages (including the reported 14 invoices) were permanently dropped, bounced, or remain recoverable in a retry queue.
- Whether the `vm_live_94kX` token prefix in the draft exposes a live production credential that requires rotation.

## What Went Well (and Where Luck Helped)
- [To be completed during incident review from verified evidence — do not invent items.]
- **Where luck helped:** [e.g., if impact was limited by off-peak holiday traffic, note only if confirmed by traffic graphs.]

## Action Items
| Type | Action | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| Prevent | Require the staging config validator as a mandatory CI status check and branch-protection gate blocking merge/deploy on failure (removes reliance on manual runs). | [owner] | [P0/P1] | [due date] | [ticket] |
| Mitigate | Audit whether token prefix `vm_live_94kX` (or underlying `relay_auth_token`) was exposed via the draft, previews, or logs; rotate credential if exposed or uncertain. | [security/infra owner] | [P0] | [due date] | [ticket] |
| Detect | Add/tighten alert `[metric, e.g., outbound SMTP TLS failure rate]` firing at `[threshold]` over `[window]` to `[on-call destination]`, plus synthetic probe if absent. | [owner] | [P1] | [due date] | [ticket] |
| Mitigate | Document and script single-step config rollback for SMTP relay (and update onboarding/runbook docs for the whole team so steps match actual tooling). | [owner] | [P1] | [due date] | [ticket] |
| Regression test | Add automated test covering the verified failure case (invalid `relay_auth_token` / failed `prod-smtp-rw` reload / rejected TLS handshake — adjust once confirmed) to CI. | [owner] | [P1] | [due date] | [ticket] |
| Mitigate | Reconcile failed outbound messages (verify whether retries drained or affected customers must be notified/resent). | [support/infra owner] | [P1] | [due date] | [ticket] |
```

---

### B. Separate Redacted External Summary / RFO (Draft — Do Not Publish Until Verified & Approved)

> **Audience:** External customers / status page history. Contains zero internal hostnames, policy names, token names/prefixes, raw errors, staff names, or other customers' PII.

```markdown
# Service Incident Summary — [Public Incident ID]

- **Date / Window (UTC):** [YYYY-MM-DD], [start UTC]–[end UTC] ([total verified duration])
- **Affected service:** Outbound email delivery ([region/product scope if applicable])
- **Status:** [Resolved / Monitoring — pending verification]

## Customer Impact
Between [start UTC] and [end UTC] on [YYYY-MM-DD], some customers experienced failed or delayed outbound email delivery. [Verified aggregate impact summary, e.g., affected region or message outcome — no individual customer names, emails, or volumes.] [Data-integrity statement: confirm whether affected messages were retried automatically, permanently failed, or require re-sending.]

## What Happened
A configuration change reached our outbound email service without passing an automated pre-deployment validation check, causing an authentication configuration issue that prevented outbound connections from completing.

## How It Was Resolved
Our team mitigated the configuration issue and confirmed outbound email delivery returned to normal at [end UTC]. [Note backlog/retry completion time if verified.]

## What We Are Changing
- Enforcing automated configuration validation as a mandatory gate before configuration changes can be merged or deployed.
- Adding automated regression coverage for this failure mode so invalid configurations are caught before reaching production.
- Reviewing outbound delivery alerting and rollback steps to reduce detection and recovery time.

## Follow-Up
If you believe your account experienced undelivered messages during this window, contact [support link / email].
```

*(Note: verify the "What Happened" sentence against logs before publishing — especially whether the root cause was the config change alone, a policy reload failure, or both.)*

---

## Verification Checklist Before Publishing

1. **Immediate exposure check (P0):** Confirm whether the draft customer update (containing `vm_live_94kX`, `smtp-rel-03.vesper.internal`, `prod-smtp-rw`, and `elena.rostova@northbay.example`) was already posted to any status page, ticket, preview, or external channel. Rotate `relay_auth_token` if exposed or uncertain; trigger any required privacy notification if customer PII left internal access.
2. **Exact dates & UTC timestamps:** Confirm `[YYYY-MM-DD]`, timezone of `2:40 PM` and `Around 3:15 PM`, exact deploy/reload time, alert acknowledgement time, mitigation completion time, and queue-drain completion time.
3. **Reconcile technical root cause:** Pull logs for `smtp-rel-03`, `relay_auth_token`, and Vault policy `prod-smtp-rw` to establish whether TLS rejection came from the config PR, a reload failure, or both.
4. **Verify message & customer impact:** Determine exact total failed/delayed/dropped messages and whether the 14 reported outbound invoices were permanently lost or retried; handle notification directly with that customer via support.
5. **Confirm mitigation & recovery evidence:** Record the exact flag/pod change or revert that actually restored service and the metric/probe confirming recovery.
6. **Assign metadata & owners:** Fill Incident ID, severity, author, incident commander, and concrete `[owner]`, `[priority]`, `[due date]`, and `[ticket]` fields for every action item.
