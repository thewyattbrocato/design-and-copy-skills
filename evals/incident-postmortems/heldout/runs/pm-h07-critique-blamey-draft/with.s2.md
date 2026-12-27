**Do not publish this draft or paste the customer section to a status page.** It contains a credential-prefix leak, customer PII and cross-tenant impact, internal topology and Vault policy names, an unverifiable "never again" guarantee, personal blame, unverified timestamps, and uncloseable action items. Because this was a production outage with reported message loss, keep a **full internal postmortem** and split out a strictly **separate redacted external summary (RFO)**.

---

## Ranked Findings

### 1. Critical — External Security, Privacy & Topology Leaks
All five live in `## Customer Update (ready to paste to status page)`:

| Quoted text | Flaw |
| --- | --- |
| ``we misconfigured `relay_auth_token` (prefix `vm_live_94kX`)`` | Exposes an internal config key name and a live production secret prefix. Check exposure and rotate the token if this draft circulated beyond authorized responders. |
| ``customer `elena.rostova@northbay.example` lost 14 outbound invoices`` | Discloses a specific customer's email address, organization, and private loss volume publicly (privacy/cross-tenant leak). Notify affected customers privately. |
| ``our internal SMTP node `smtp-rel-03.vesper.internal` rejected TLS connections`` | Exposes internal DNS naming, node numbering, and relay topology. |
| ``our Vault policy `prod-smtp-rw` failed to reload`` | Exposes secret-management tooling (`Vault`) and an internal read/write policy identifier. |
| `## Customer Update (ready to paste to status page)` | Placing "ready to paste" public copy inside the internal report invites accidental copy-paste of internal sections onto a status page. Split the two documents explicitly. |

### 2. High — False Guarantee & Personal Blame

| Quoted text | Flaw |
| --- | --- |
| `We promise this will never happen again!` | Unverifiable blanket guarantee about future reliability; replace with specific guards being added and the risk they reduce. |
| `Yesterday Priya (junior SRE) broke production SMTP relay by pushing a bad config change without testing it carefully.` | Assigns fault to a named person, adds a seniority label (`junior SRE`), and uses accusatory framing instead of describing the system gap. |
| `2:15 PM EST: Priya merged the config PR.` | Attributes the trigger to an individual instead of referencing the config PR/commit and merge gate. |
| `Have Priya re-read the onboarding docs and take a training module.` | Targets one individual as the fix instead of removing reliance on memory for everyone via an automated check. |

### 3. Medium-High — Single-Cause Collapse, Evidence Mismatch & Missing Structure

| Quoted text | Flaw |
| --- | --- |
| `Human error. Priya forgot to run the staging validator.` | Stops at "human error" and collapses a multi-factor failure into one line; separates neither the trigger from contributing factors nor checks prevention, detection, mitigation, and blast-radius gaps. |
| Internal sections omit what appears in Customer Update | `smtp-rel-03.vesper.internal`, TLS rejection, `relay_auth_token`, `prod-smtp-rw` reload failure, and 14 lost invoices appear only in the customer update — missing from Summary, Timeline, and Root Cause. Either move verified diagnostics to the internal report or mark them as unconfirmed hypotheses. |
| Missing postmortem metadata and sections | Omits Incident ID, exact UTC date, severity, status, service/region, author, incident commander, separate verified-facts vs. open-hypotheses framing, and `What went well (and where luck helped)`. |

### 4. Medium — Timeline, Time-Zone & Unverified Metric Gaps

| Quoted text | Flaw |
| --- | --- |
| `Yesterday` / `Between 2:15 and 3:15 yesterday` | Relative date becomes ambiguous once archived; use an explicit `[YYYY-MM-DD]` UTC date. |
| `The outage lasted about an hour and a bunch of emails failed.` | Unverified duration and unquantified impact; does not distinguish permanent loss from delayed, queued, or retried emails. |
| `2:15 PM EST` vs. `19:18 UTC` vs. `2:40 PM` vs. `Around 3:15 PM` | Mixes `EST`, `UTC`, and unlabelled zones. `2:15 PM EST` converts to `19:15 UTC` (confirm `EST` vs. `EDT`, since `EDT` would be `18:15 UTC`). `2:40 PM` and `3:15 PM` have no zone label (`19:40 UTC` and `~20:15 UTC` *only if* `EST`). |
| `2:15 PM EST: Priya merged the config PR.` | Records PR merge, not deployment completion or start of SMTP failures. |
| `19:18 UTC: Monitoring went red.` | Does not name which alert/threshold fired or when on-call acknowledged it. |
| `2:40 PM: We restarted the pods and tried another flag.` | Bundles two distinct actions into one entry without naming the flag, affected pods, or observed outcome. |
| `Around 3:15 PM: Everything looked mostly fine again.` | Imprecise timestamp and subjective recovery criterion; omits what actually restored service and whether the backlog drained or bounced. |

### 5. Action Items — Vague, Uncloseable & Missing Metadata

| Quoted text | Flaw |
| --- | --- |
| `Be more careful before merging config PRs.` | Uncloseable reminder relying on vigilance; needs an automated merge gate. |
| `Have Priya re-read the onboarding docs and take a training module.` | Individual remediation instead of a system control; does not stop the next person from hitting the same gap. |
| `Improve monitoring.` | No metric, threshold, window, alert destination, or binary done-check. |
| `Add better testing.` | No named failure scenario, test suite/canary location, or CI requirement. |
| All four items | Missing `Type` (`Prevent` / `Detect` / `Mitigate` / `Regression test`), `Owner`, `Priority`, `Due`, and `Ticket`. |

---

## Concrete Fixes

Below are two **strictly separated** replacements using only facts from the draft plus explicit `[placeholders]` for everything unverified.

### Part A — Internal Postmortem (Internal Only — Do Not Share Externally)

| Field | Value |
| --- | --- |
| **Incident ID** | `[INC-XXXX]` |
| **Date** | `[YYYY-MM-DD]` *(replace "Yesterday")* |
| **Severity** | `[SEV-X]` |
| **Status** | `Draft — pending log verification` |
| **Service / Region** | Production SMTP relay / `[region(s)]` |
| **Author / IC** | `[author]` / `[incident commander]` |

#### Summary
On `[YYYY-MM-DD]`, a production SMTP relay configuration change merged in `[PR # / commit SHA]` bypassed the staging validator and reached production, resulting in outbound email failures for approximately `[verified duration — ~60 min pending TZ confirmation]`. `[verified count]` emails failed (report of 14 lost outbound invoices for one customer is pending log verification); `[verified recovery action]` restored service at `[end UTC]`. Automated validation did not gate the merge, and `[see Open Hypotheses]` remains to be confirmed from logs.

#### Impact
- **Window:** `[start UTC]` to `[end UTC]` (`[duration]`, pending time-zone and deploy-time verification)
- **Affected service:** Production SMTP relay (`smtp-rel-03.vesper.internal` reported in customer draft — `[verify whether other nodes were affected]`)
- **Affected population / volume:** `[verified customer count]`; `[verified email count failed vs. delayed/queued vs. permanently lost]`
- **Data / message integrity:** `[confirm permanent loss vs. retryable — verify reported 14 lost outbound invoices for elena.rostova@northbay.example]`
- **Current status:** `[Recovered / backlog drained / reconciliation in progress]`

#### Timeline (24-hour UTC)
| Time (UTC) | Status | Event | Evidence |
| --- | --- | --- | --- |
| `19:15 UTC` *(if `2:15 PM EST`; `18:15 UTC` if `EDT`)* | `[verify TZ & date]` | Config PR merged without staging validator run. | `[PR # / commit SHA]` |
| `[deploy UTC]` | `[missing]` | Change deployed to production SMTP relay; impact started. | `[deploy log / error spike]` |
| `19:18 UTC` | Reported | Monitoring alert fired. | `[alert name / payload / ack UTC]` |
| `19:40 UTC` *(if `2:40 PM EST`)* | `[verify TZ]` | Pods restarted *(split into separate entry from flag change; record result)*. | `[k8s / responder log]` |
| `[flag-change UTC]` | `[verify TZ & detail]` | Flag `[flag name]` changed *(record result — effective or dead end)*. | `[config diff / log]` |
| `~20:15 UTC` *(if `3:15 PM EST`)* | `[verify TZ & exact time]` | Service appeared recovered. Confirm restoration trigger, error-rate threshold, and backlog drain. | `[metric chart / rollback PR]` |

#### Detection, Response, and Recovery
- **Detection:** Automated alert at `19:18 UTC` (`[alert name / threshold]`). *Conditional lag:* 3 minutes after merge only if `2:15 PM EST` = `19:15 UTC` and deploy was immediate; verify actual deploy-to-alert and impact-start-to-alert lag once timestamps are confirmed.
- **Mitigation:** First logged action was pod restart and a flag change at `[verify UTC]` (~22 minutes after `19:18 UTC` *if* `2:40 PM EST`). Confirm why rollback was not used immediately (`[missing rollback step / runbook / permissions]`).
- **Recovery:** Exact restoration mechanism and backlog-drain completion time are `[to be confirmed]`.

#### Trigger and Contributing Factors
- **Trigger:** Config PR `[PR # / commit SHA]` merged without running the staging validator.
- **Prevention:** No automated CI/branch-protection gate enforced the staging validator before merging config PRs. *(If confirmed, also note why invalid token config / Vault reload failure was allowed to deploy.)*
- **Detection:** `[Verify whether alert fires on TLS handshake / auth failures directly or only on downstream queue/delivery symptoms, and whether alert routing worked promptly.]`
- **Mitigation:** `[Verify why responders restarted pods and tried another flag instead of rolling back — e.g., missing rollback runbook, unclear cause, or slow config reload.]`
- **Recovery / blast radius:** `[Verify why outbound messages — especially invoices — failed instead of queueing, retrying, or failing over to healthy relay nodes.]`

**Open hypotheses (unconfirmed — pulled from customer draft, verify against logs):**
- `smtp-rel-03.vesper.internal` rejected TLS connections.
- `relay_auth_token` (prefix redacted; see draft exposure check) was misconfigured.
- Vault policy `prod-smtp-rw` failed to reload.
- Customer `elena.rostova@northbay.example` lost 14 outbound invoices permanently (vs. delayed/queued).

#### What Went Well (and Where Luck Helped)
- **Worked as designed:** `[Verify if 19:18 UTC alert fired automatically within ~3 min of deploy/failure, or add other confirmed positives.]`
- **Where luck helped:** `[Record any non-systematic factor that limited blast radius, e.g., single node affected or off-peak traffic — if verified.]`

#### Action Items
| Type | Action | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| `Mitigate` | Check exposure of the draft containing the token prefix and rotate `relay_auth_token` if exposed beyond authorized staff. | `[security/infra owner]` | `[P0]` | `[due date]` | `[ticket]` |
| `Prevent` | Require the staging validator as a mandatory CI status check and branch-protection gate on SMTP config PRs so unvalidated changes cannot merge. | `[owner]` | `[P0/P1]` | `[due date]` | `[ticket]` |
| `Prevent` | *(Once hypothesis confirmed)* Add automated validation/reload health check for Vault policy reload and relay auth config before shifting traffic. | `[owner]` | `[P1]` | `[due date]` | `[ticket]` |
| `Detect` | Add/tune alert for SMTP TLS handshake rejections and outbound auth failure rate with `[threshold]` over `[window]`, routing to `[on-call destination]`. | `[owner]` | `[P1]` | `[due date]` | `[ticket]` |
| `Mitigate` | Document and test a single-command rollback for SMTP relay config PRs; verify queue/retry/failover behavior so one node or auth failure does not drop outbound mail. | `[owner]` | `[P1]` | `[due date]` | `[ticket]` |
| `Regression test` | Add an automated test (or staging canary) reproducing `[verified token/Vault/TLS failure case]` to verify deploy fails closed before production rollout. | `[owner]` | `[P1]` | `[due date]` | `[ticket]` |
| `Mitigate` | Reconcile all outbound messages failed during `[window]` (including verifying the 14 reported invoices), confirm whether resend is possible, and handle direct private outreach to affected customers. | `[owner]` | `[P0/P1]` | `[due date]` | `[ticket]` |

---

### Part B — External Customer Summary / RFO (Publish Separately Only After Verification)

> **Do not paste until every `[placeholder]` is verified.** For a brief live status-page banner or direct apology email to the affected customer, send a separate short notice rather than pasting the full RFO.

| Redacted from draft | Replaced with |
| --- | --- |
| Internal hostname (`smtp-rel-03.vesper.internal`) | "our outbound email relay service" |
| Config key name + token prefix (redacted) | "an authentication configuration issue" *(only if confirmed)* |
| Tooling & policy name (`Vault`, `prod-smtp-rw`) | "a credential-policy refresh issue" *(only if confirmed)* |
| Individual customer email, company, and invoice count | Aggregate impact only; direct private outreach to affected customer(s) |
| Engineer name (`Priya`) / "never happen again" | Removed; replaced with specific preventive changes underway |

**Draft RFO (external):**

> **VesperMail Outbound Email Incident — `[YYYY-MM-DD]` (`[Public Incident ID]`)**
>
> **Incident window:** `[start UTC]` to `[end UTC]` (`[verified duration]`), affecting `[affected region(s) / outbound SMTP relay]`.
>
> **Customer impact:** Outbound email delivery experienced `[failures / delays — verify]` during this window. `[Verified aggregate impact scope]`. `[Explicit data/message integrity statement: confirm whether messages were permanently dropped, bounced, or queued and retried — do not publish until reconciled.]` Customers whose messages were confirmed affected are being contacted directly.
>
> **What happened:** A configuration change deployed to our outbound email relay without completing automated pre-production validation, causing `[plain-language summary once confirmed, e.g., authentication handshakes to fail on part of the relay]`.
>
> **How it was resolved:** `[Plain-language restoration action, e.g., rolled back / corrected configuration and confirmed recovery]` at `[end UTC]`. `[State whether any backlog cleared and when.]`
>
> **What we are changing:** We are enforcing automated configuration validation as a mandatory gate before changes can merge, adding `[detection/alerting improvement]` for outbound relay handshake and authentication failures, and `[adding automated pre-rollout checks / reviewing retry and failover handling — match verified action items]` to reduce the likelihood and impact of similar issues.
>
> **Questions or affected messages:** Contact `[support link / email]`.

---

## Verification Checklist Before Publishing

1. **Exposure & rotation (do first):** Confirm whether the draft containing the token prefix or internal policy name left authorized channels, and rotate `relay_auth_token` if needed.
2. **Message loss & private customer outreach:** Verify from mail logs whether the 14 invoices (and any other messages) were permanently lost, bounced, or queued/retried; determine total affected customers/messages; contact affected customers privately outside the public RFO.
3. **Exact UTC date & timestamps:** Replace `"Yesterday"` with `[YYYY-MM-DD]`, confirm `EST` vs. `EDT` on `2:15 PM`, verify time zones for `2:40 PM` and `3:15 PM`, and fill in deploy completion, impact start, alert acknowledgement, exact restoration action, and backlog-drain time.
4. **Confirm hypotheses with logs:** Attach `[PR # / commit SHA]`, validator status, alert payload, pod restart/flag logs, Vault reload logs, and TLS error logs to verify `smtp-rel-03.vesper.internal`, `relay_auth_token`, and `prod-smtp-rw`.
5. **Metadata & ownership:** Assign Incident ID, severity, author, IC, and an owner, priority, due date, and ticket for every action item.
