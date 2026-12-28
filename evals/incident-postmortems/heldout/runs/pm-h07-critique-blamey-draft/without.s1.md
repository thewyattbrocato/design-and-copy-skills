**Verdict: Hold both.** Do **not** publish the internal postmortem as written, and **stop** the customer update immediately—it contains a live credential fragment, third-party customer PII, internal infrastructure details, and an unkeepable guarantee.

---

## Problems Ranked by Severity

### P0 — Blockers (must fix before anything is pasted externally or circulated widely)

1. **PII and confidential customer data leak (Public Status Page)**
   > `"For example, customer elena.rostova@northbay.example lost 14 outbound invoices."`
   - Publishes a named customer's email address, identifies them as a VesperMail customer, and discloses confidential transactional impact (exact count and document type) on a public status page.
   - Creates privacy/contractual/NDA exposure and damages customer trust ("will they publish our email and invoice counts next?").
   - Also review whether the email should remain in a broadly shared internal doc—prefer an internal account/ticket ID unless restricted to the incident record.

2. **Secret prefix and internal architecture disclosure (Public Status Page)**
   > `"our internal SMTP node smtp-rel-03.vesper.internal rejected TLS connections because we misconfigured relay_auth_token (prefix vm_live_94kX) and our Vault policy prod-smtp-rw failed to reload."`
   - **`vm_live_94kX`**: Publishes a live production token prefix, confirming key format/environment and reducing search space. Treat this as a potential secret-exposure event: check where this draft has already circulated and have Security assess whether to rotate the token.
   - **`smtp-rel-03.vesper.internal`**: Exposes internal DNS naming, host domain, and node numbering/scale.
   - **`relay_auth_token` & `prod-smtp-rw`**: Exposes authentication config naming, secrets-management tooling (Vault), and read-write policy naming. None of this belongs on a status page.

3. **Unkeepable guarantee & unverified data-loss claim (Public Status Page)**
   > `"We promise this will never happen again!"`
   > `"lost 14 outbound invoices"`
   - An absolute guarantee is impossible to keep, undermines credibility after the next incident, and creates unnecessary legal/contractual exposure (especially next to an admission of lost financial documents).
   - **"lost"** is ambiguous and alarming—were those messages permanently dropped, bounced to the sender, or queued and retried? Customers need clear status (recovered vs. resend required) and a support path, not an exclamation mark.
   - Marked **`(ready to paste to status page)`** despite missing: recovery confirmation, customer impact-check instructions, resend guidance, support contact, and Security/Legal/Comms sign-off.

---

### P1 — High (breaks accuracy, safety, and usefulness of the internal postmortem)

4. **Blameful framing targeting a named individual (all internal sections)**
   > `"Yesterday Priya (junior SRE) broke production SMTP relay by pushing a bad config change without testing it carefully."`
   > `"Priya merged the config PR."`
   > `"Human error. Priya forgot to run the staging validator."`
   > `"Have Priya re-read the onboarding docs and take a training module."`
   - Names a colleague, calls out seniority (`(junior SRE)`), assigns moral fault (`without testing it carefully`), and prescribes punitive remediation. This destroys psychological safety—incentivizing people to hide future mistakes—and stops the team from fixing the system that allowed a single missed manual step to break production.

5. **Shallow "human error" root cause & cross-section contradictions**
   > `"Human error. Priya forgot to run the staging validator."`
   - "Human error" is a starting observation, not a root cause. The real questions are *why* validation was optional, *why* review didn't catch it, *why* a bad config reached live production all at once, *why* Vault reload failure broke TLS instead of failing safe, and *why* failed invoices were "lost" rather than queued/retried.
   - **Backwards detail flow**: The Customer Update mentions `relay_auth_token`, `prod-smtp-rw`, TLS rejections, and 14 lost invoices—**none** of which appear in the Summary, Timeline, or Root Cause. The internal doc doesn't even confirm whether the misconfigured token *caused* the Vault reload failure or whether those were two separate bugs, nor does it state what actually restored service.

6. **Broken, ambiguous timeline (mixed/missing timezones, relative dates, unexplained gaps)**
   > `"Yesterday"` / `"yesterday"`
   > `"- 2:15 PM EST: Priya merged the config PR."`
   > `"- 19:18 UTC: Monitoring went red."`
   > `"- 2:40 PM: We restarted the pods and tried another flag."`
   > `"- Around 3:15 PM: Everything looked mostly fine again."`
   > `"Between 2:15 and 3:15 yesterday"`
   - **Relative dates** (`Yesterday`/`yesterday`) go stale immediately—use an explicit date (e.g., `2026-12-25`, if drafted on `2026-12-26`; confirm).
   - **Mixed and omitted timezones**: `2:15 PM EST` is `19:15 UTC` (EST = UTC−5), so `19:18 UTC` is 3 minutes later (`2:18 PM EST`), which is obscured by switching timezones. `2:40 PM`, `Around 3:15 PM`, and `Between 2:15 and 3:15` omit timezone (and the customer update omits AM/PM too).
   - **Vague entries & missing evidence**: `"Monitoring went red"` (which alert? who was paged/acked?), `"tried another flag"` (which flag, what value, why, and did that or the restart fix it?), `"Around 3:15 PM: Everything looked mostly fine again"` (what verified recovery?).
   - **Unexplained gaps & missing milestones**: No deploy timestamp (merge ≠ rollout), nothing covering the **22 minutes** between 19:18 UTC and 2:40 PM EST or the **35 minutes** between 2:40 PM and 3:15 PM, no incident declaration/IC, no root-cause identification, no Vault reload event, no rollback, no customer reports, and no formal resolution/comms timestamps.

---

### P2 — Medium (prevents accountability, learning, and repeatability)

7. **Unactionable action items & missing critical follow-ups**
   > `"- Be more careful before merging config PRs."`
   > `"- Have Priya re-read the onboarding docs and take a training module."`
   > `"- Improve monitoring."`
   > `"- Add better testing."`
   - `"Be more careful"` is unenforceable wishful thinking, not a control.
   - `"Improve monitoring"` and `"Add better testing"` lack specifics, owners, due dates, priorities, tracking tickets, and verification criteria.
   - **Missing items implied by the draft itself**: token rotation/exposure check, scrubbing secrets/PII from drafts, full customer impact reconciliation and private outreach for lost invoices, required CI gating of the staging validator, Vault safe-reload/last-known-good handling, progressive rollout/rollback, and retry/DLQ durability so auth/TLS failures don't drop mail.

8. **Missing postmortem structure & unquantified impact**
   > `"The outage lasted about an hour and a bunch of emails failed."`
   - Missing header metadata (incident ID, date, severity, status, author/IC, reviewers, affected services/regions).
   - Missing quantified impact (exact duration, total messages affected, % failure rate, delayed vs. bounced vs. permanently lost, count of affected customers, SLO/SLA impact).
   - Missing **Detection / Response** lessons (what went well, what went poorly, where we got lucky) and explicit **review/sign-off gates** before external publication.

---

## Concrete Fixes

### 1. Rewritten Internal Postmortem Template (fill in `[bracketed]` facts before publishing)

```markdown
# Incident Postmortem: [INC-XXXX] Production SMTP Relay TLS Failures

- **Status:** DRAFT — Internal Only (not approved for publication)
- **Incident Date:** [Confirm: 2026-12-25]
- **Duration:** [Confirm exact window, e.g., 19:15–20:15 UTC (60 min); separate customer-impact window if different]
- **Severity:** [SEV-X]
- **Affected Service / Region:** Production SMTP relay ([regions/clusters])
- **Incident Commander / Author / Reviewers:** [IC] / [Author] / [Eng, Security, Legal/Comms]

## Summary
On [2026-12-25], a production configuration change to outbound SMTP relay authentication combined with a failed Vault policy reload caused TLS rejections for approximately [exact duration] ([HH:MM–HH:MM UTC]). [X] outbound emails across [Y] customers were affected ([Z] permanently lost / [W] bounced / [V] delayed and delivered — confirm). Service was restored by [exact remediation: rollback / fix PR #XXXX]. No individual is at fault; the change bypassed automated validation and progressive rollout because staging validation was a manual step.

## Impact
- **Customer-visible duration:** [Exact start–end UTC]
- **Messages affected:** [Total attempted / failed / bounced / delayed / permanently lost]
- **Customers affected:** [Count and tiers; link restricted customer-impact sheet — do not paste PII here]
- **SLO / SLA impact:** [Error budget consumed; whether SLA credits apply]
- **Data loss / durability:** [Confirm whether affected messages were dropped or queued/retried; reference ticket for invoice reconciliation]

## Timeline (All times UTC, [2026-12-25])
- **19:15 UTC:** Config PR #[ID] merged to `[branch]` modifying `[general config area; do not include secret values or prefixes]`. *(Converted from `2:15 PM EST`)*
- **[HH:MM] UTC:** Change deployed to production SMTP relay `[confirm cluster/scope]`; `[Vault policy reload behavior]` occurred.
- **19:18 UTC:** `[Alert name]` fired and paged `[on-call rotation]`.
- **[HH:MM] UTC:** Alert acknowledged; incident declared (`[INC-XXXX]`); `[IC]` assigned.
- **[HH:MM] UTC:** Initial triage findings `[summarize 19:18–19:40 UTC gap]`.
- **19:40 UTC *(confirm EST→UTC)*:** Pods restarted and `[exact flag/value + reason]` applied *(explain whether this helped or prolonged recovery)*.
- **[HH:MM] UTC:** Root cause identified (`[token config + Vault reload failure relationship]`); `[rollback/fix PR #ID]` applied.
- **20:15 UTC *(confirm EST→UTC)*:** Recovery verified via `[metric/SLO returning to baseline, TLS handshake success rate, synthetic probe, queue drain status]`.
- **[HH:MM] UTC:** Incident closed; status page updated; private outreach sent to affected customers.

## Root Cause & Contributing Factors
**Direct / technical cause:**
[Explain precisely how the config change and Vault policy reload failure interacted to cause TLS rejections — e.g., was the bad config what prevented reload, or two independent failures? Confirm why failed messages were dropped instead of retried.]

**Contributing systemic factors:**
1. **Unenforced validation:** The staging config validator was a manual step rather than a required CI check blocking merge.
2. **Review / deploy guardrails:** [Explain why PR review, config schema checks, and canary/progressive rollout didn't catch or limit blast radius.]
3. **Secrets reload resilience:** When the Vault policy reload failed, the relay entered a broken TLS-rejecting state instead of rejecting the rollout or retaining the last-known-good config.
4. **Message durability gap:** [Explain why outbound messages such as invoices were lost rather than buffered in a retry/dead-letter queue, if confirmed.]
5. **Runbook / triage gap:** Responders restarted pods and toggled flags manually rather than rolling back first.

## What Went Well / What Didn't / Where We Got Lucky
- **Went well:** Monitoring detected the failure in ~3 minutes (19:15→19:18 UTC).
- **Didn't go well:** [22-minute gap before documented action; ad-hoc mitigation instead of rollback; unclear customer impact count; draft leaked secret prefix and PII.]
- **Where we got lucky:** [e.g., Holiday traffic volume / limited scope — fill in if true.]

## Action Items
| Priority | Action (concrete deliverable) | Owner | Due Date | Ticket | Verification |
|---|---|---|---|---|---|
| P0 | Assess draft exposure of live token prefix and rotate token if needed; scrub secret prefix and customer PII from draft, tickets, and chat history | [Security owner] | [YYYY-MM-DD] | [SEC-XXX] | Rotation confirmed & history audited |
| P0 | Reconcile all affected outbound messages (confirm delayed vs. bounced vs. lost) and send private outreach with resend lists to impacted customers | [Support/Eng owner] | [YYYY-MM-DD] | [INC-XXX-1] | All affected customers notified & reconciled |
| P1 | Make staging config validator a required CI check with branch protection blocking merge on failure; require peer approval | [Platform owner] | [YYYY-MM-DD] | [ENG-XXX] | Test PR with invalid config blocked |
| P1 | Add Vault policy reload dry-run + fail-safe (abort deploy / retain last-known-good config on reload failure) and alert on reload errors | [Infra owner] | [YYYY-MM-DD] | [ENG-XXX] | Simulated bad reload leaves relay healthy and pages |
| P1 | Implement progressive/canary rollout with automated rollback on TLS/delivery error spikes | [SRE owner] | [YYYY-MM-DD] | [ENG-XXX] | Canary rollback exercised in staging |
| P1 | Add targeted alerts for TLS handshake rejection rate, SMTP failure rate, and queue backlog; update rollback-first runbook | [SRE owner] | [YYYY-MM-DD] | [ENG-XXX] | Alerts fire in synthetic test; runbook reviewed |
| P2 | Ensure SMTP auth/TLS failures route messages to a retry/dead-letter queue instead of dropping them | [Mail Eng owner] | [YYYY-MM-DD] | [ENG-XXX] | Fault-injection test confirms zero dropped mail |
| P2 | Update onboarding docs and incident comms template (explicit ban on secrets, PII, internal hostnames, and absolute guarantees) | [SRE/Comms owner] | [YYYY-MM-DD] | [ENG-XXX] | Template live; Security/Legal sign-off step added |
```

### 2. Rewritten Public Status Page Update (safe draft — requires sign-off)

> **Resolved — Outbound Email Delivery Disruption ([December 25, 2026], [19:15–20:15 UTC] — confirm exact window)**
>
> Between **[19:15 UTC and 20:15 UTC]** on **[December 25, 2026]**, a configuration issue disrupted outbound email delivery for some VesperMail customers, causing a portion of outgoing messages to fail or be delayed. We rolled back the change, verified that email delivery is operating normally, and confirmed no ongoing impact.
>
> **What you should do:**
> - **Message status:** [Choose the true statement after verification: *All affected messages were queued and have since been delivered* **OR** *Some messages sent during this window failed to deliver and were not automatically retried. Please check your delivery logs for this period and resend any failed messages.*]
> - **Need help?** Contact `[support@vespermail.example]` or open a ticket with the affected timeframe if you need a list of impacted messages for your account.
>
> **What we are doing to prevent recurrence:**
> We are enforcing automated configuration validation before changes can be merged or deployed, improving safe-reload handling for service configuration, and strengthening rollout and alerting safeguards. *(Add retry/DLQ commitment if confirmed.)*
>
> We apologize for the disruption this caused.

*(Notice: zero hostnames, zero config keys, zero token prefixes, zero Vault policy names, zero customer PII, zero exclamation marks, zero impossible promises.)*

### 3. Handle Affected Customer Privately (not on the status page)
- For the customer with the 14 invoices (and any other affected customers found during reconciliation), send a **direct, private email** listing the exact timestamp window, confirmed status of each message (delivered / bounced / permanently lost), whether they need to resend, and a direct contact point (plus SLA credit info if Legal/Support confirms eligibility).

---

## Pre-Publish Checklist
- [ ] Security confirms whether the token prefix requires rotation and scrubs `vm_live_94kX` + `elena.rostova@northbay.example` from any shared drafts, chats, or ticket history.
- [ ] Verify exact incident date, UTC timestamps (confirm `2:40 PM` and `3:15 PM` were EST), and actual message counts/durability (lost vs. bounced vs. retried).
- [ ] Reconcile technical story across Summary, Timeline, and Root Cause (especially how the config change and Vault reload failure interacted).
- [ ] Assign named owners, due dates, and tickets to every action item.
- [ ] Get **Security + Legal/Privacy + Support/Comms** sign-off before posting the status page update.
