**Verdict: Hold both.** Do not paste the Customer Update to the status page, and do not publish the internal postmortem until the P0 and P1 issues below are fixed.

---

### Ranked Problems (with quoted evidence)

#### P0 — Publish Blockers (Security, Privacy & Liability)

1. **Secret field name and live token prefix leaked publicly**
   - Quote: ``we misconfigured `relay_auth_token` (prefix `vm_live_94kX`)``
   - Problem: Publishes an internal credential identifier, environment convention (`vm_live_`), and part of a live token. That aids targeting/guessing and violates secret-handling hygiene—even inside an internal doc, token prefixes should not be pasted. Confirm whether the underlying token should be rotated and scrub this string from draft/version history.

2. **Internal infrastructure and Vault policy details leaked publicly**
   - Quotes: ``internal SMTP node `smtp-rel-03.vesper.internal` ``, ``our Vault policy `prod-smtp-rw` ``
   - Problem: Exposes internal DNS/host naming, node numbering, your secrets platform (Vault), and an exact read-write policy name—free reconnaissance for attackers.

3. **Third-party customer PII and business impact exposed on a public page**
   - Quote: ``customer `elena.rostova@northbay.example` lost 14 outbound invoices.``
   - Problem: Publicly discloses another customer’s email address, domain, and specific financial/operational loss—a confidentiality breach with privacy/contractual risk. Calling messages `"lost"` without clarifying whether they are queued, bounced, or permanently dropped also invites unnecessary panic.

4. **Absolute reliability promise creates credibility and legal risk**
   - Quote: `We promise this will never happen again!`
   - Problem: No mail system can guarantee zero future outages. Absolute promises hurt trust on the next incident and can create avoidable SLA/liability exposure. State concrete preventive controls instead.

---

#### P1 — Process Failures (Blame, Shallow Root Cause & Unactionable Fixes)

5. **Individual blame and loaded framing instead of blameless analysis**
   - Quotes:
     - `Yesterday Priya (junior SRE) broke production SMTP relay by pushing a bad config change without testing it carefully.`
     - `Priya forgot to run the staging validator.`
     - `Have Priya re-read the onboarding docs and take a training module.`
   - Problem: Naming an engineer—and calling out `(junior SRE)`—turns the doc into a blame artifact, suppresses candid incident reporting, and assumes intent/negligence (`"without testing it carefully"`, `"forgot"`). If a single manual oversight by a junior engineer can break production SMTP relay, the failure belongs to the **guardrails**, not the person.

6. **“Human error” stops at the trigger instead of finding the systemic root cause**
   - Quote: `Human error. Priya forgot to run the staging validator.`
   - Problem: Human error is a starting point, never a root cause. Missing questions: Why wasn’t the staging validator enforced in CI? Why did peer review/branch protection allow the merge? Why did config reload fail closed instead of rolling back or isolating on canary? What allowed a bad change to impact production for ~60 minutes?

7. **Action items are vague, punitive, unowned, and mismatched to the evidence**
   - Quotes:
     - `Be more careful before merging config PRs.`
     - `Have Priya re-read the onboarding docs and take a training module.`
     - `Improve monitoring.`
     - `Add better testing.`
   - Problem: None of these have an owner, due date, tracking ticket, or verifiable exit criteria. `"Be more careful"` is unenforceable; retraining one person does not protect the next engineer. Worse, `"Improve monitoring"` contradicts the timeline: if `2:15 PM EST` = `19:15 UTC`, monitoring went red in **3 minutes** (`19:18 UTC`)—the visible lag was actually **22 minutes to first action** (`19:18` → `19:40 UTC`, assuming EST) and **35 minutes to recovery** (`19:40` → `~20:15 UTC`).

---

#### P2 — Accuracy, Consistency & Completeness

8. **Internal and customer sections contradict each other / introduce unverified facts**
   - Internal draft mentions only a `"bad config change"` and `"staging validator"`.
   - Customer Update introduces `"rejected TLS connections"`, `` `relay_auth_token` ``, and `"Vault policy ... failed to reload"`.
   - Problem: Every external technical claim must trace back to verified internal findings. As written, readers cannot tell whether the internal draft omitted the real failure mechanism or the customer draft guessed.

9. **Relative dates, mixed/missing timezones, and vague operational wording**
   - Quotes: `Yesterday`, `lasted about an hour`, `a bunch of emails failed`, `2:15 PM EST`, `19:18 UTC`, `2:40 PM`, `Around 3:15 PM`, `We restarted the pods and tried another flag.`, `Everything looked mostly fine again.`
   - Problem:
     - `"Yesterday"` rots immediately—use an absolute ISO date (`YYYY-MM-DD`).
     - Mixing `EST`, `UTC`, and unlabeled times forces mental conversion and creates ambiguity (e.g., if `EST` was written casually when `EDT` was meant, `2:15 PM EDT` = `18:15 UTC`, changing detection lag from 3 min to **63 min**).
     - No explanation of **which** flag was changed, **why** the restart didn’t restore service, or **how** recovery was verified (`"looked mostly fine"` is not verification).

10. **Missing impact quantification, customer next steps, and standard postmortem metadata**
    - Missing internally: Incident ID, severity (`SEV-X`), absolute date/duration, PR/commit link, incident commander, affected regions/customers, exact count of failed vs. queued/retried emails, detection/escalation/mitigation breakdown, contributing factors, and data-recovery status (e.g., what happened to those 14 invoices?).
    - Missing externally: Exact UTC window + date, whether affected emails were queued/auto-retried or dropped, explicit customer action steps (e.g., resend? check bounce logs?), how customers can verify if they were impacted, and a support contact link.
    - Structural hazard: Putting `"ready to paste to status page"` inside the internal engineering doc without a comms/security/legal gate increases the risk of accidental copy-paste leaks.

---

### Concrete Fixes

Fill every `[bracketed]` field from verified logs and tickets before publishing—do not estimate or invent values.

#### 1. Internal Postmortem (Rewritten)

```markdown
# VesperMail Outage Postmortem — [INC-XXXX]

| Field | Value |
| --- | --- |
| Date | [YYYY-MM-DD] |
| Severity | [SEV-X] |
| Duration | [HH:MM–HH:MM UTC] ([X] min) |
| Status | [Draft / Reviewed / Published] |
| Incident Commander | [Name or Role] |
| Author(s) | [Name(s)] |
| Affected Service | Production SMTP relay ([region/cluster]) |
| Related Links | PR #[XXXX], Incident channel/ticket [link] |

## Summary
On [YYYY-MM-DD], a configuration change merged to production SMTP relay without passing automated staging validation caused [TLS connection rejections / relay failures] for [X] minutes ([HH:MM–HH:MM UTC]). Approximately [X,XXX] outbound messages ([X]% of traffic) across [N] customers [failed permanently / were bounced / were queued and retried]. Service was restored at [HH:MM UTC] by [exact rollback/fix].

## Impact
- **Duration:** [X] min ([HH:MM UTC] to [HH:MM UTC])
- **Message impact:** [X] delivered after retry, [X] bounced, [X] permanently dropped (requires sender resend)
- **Customer scope:** [N] tenants/domains affected ([internal link to affected-account list — do not paste PII here])
- **SLA / error-budget impact:** [Details]

## Timeline (All times UTC)
- **[YYYY-MM-DD HH:MM UTC]:** Config PR #[XXXX] merged without passing staging validation gate.
- **[HH:MM UTC]:** [Rollout completed / Vault reload failed / TLS rejections began — cite metric/log].
- **[HH:MM UTC]:** Monitoring alert `[alert-name]` fired ([X] min after merge).
- **[HH:MM UTC]:** On-call acknowledged alert ([explain X-min response gap, if any]).
- **[HH:MM UTC]:** Initial mitigation attempted: pods restarted and `[flag-name]` set to `[value]` ([result]).
- **[HH:MM UTC]:** [Actual fixing action: PR reverted / policy reloaded / secret rotated].
- **[HH:MM UTC]:** Recovery verified: SMTP error rate returned to baseline (<[X]%), synthetic TLS probe green, and retry queue drained.

## Root Cause & Contributing Factors
- **Trigger:** PR #[XXXX] introduced an invalid SMTP relay configuration ([reconcile exact mechanism: auth token config / Vault policy reload — no secret values or prefixes]).
- **Systemic root cause:** Staging config validation was a manual step rather than a mandatory CI/CD merge gate, and production rollout lacked [schema/reload preflight check / canary / automatic rollback] when reload failed.
- **Contributing factors:**
  - [e.g., No required peer approval on production SMTP config paths]
  - [e.g., Runbook lacked a clear rollback step, delaying recovery by X min during manual flag debugging]
  - [e.g., Alert lacked direct link to recent config deployments / synthetic TLS probe]

## Action Items

| Type | Action | Owner | Due Date | Verification / Exit Criteria | Status |
| --- | --- | --- | --- | --- | --- |
| Preventive | Make staging config validator a required CI check + branch protection rule on production SMTP config paths | [@owner] | [YYYY-MM-DD] | PR merge blocked in test repo when validator fails | [Open / Ticket] |
| Preventive | Add pre-reload config validation and fail-safe rollback (keep last-known-good config/policy on reload error) | [@owner] | [YYYY-MM-DD] | Automated test confirms bad config preserves active relay | [Open / Ticket] |
| Detective | Add deploy-to-alert correlation annotation and update alert/runbook with direct rollback steps | [@owner] | [YYYY-MM-DD] | Runbook tested in staging; alert links directly to rollback | [Open / Ticket] |
| Security | Verify whether credential referenced in the draft requires rotation and purge token prefix from doc/chat/git history | [@owner] | [YYYY-MM-DD] | Rotation completed (or confirmed unnecessary) and history scrubbed | [Open / Ticket] |
| Remediation | Reconcile all affected outbound messages (including failed invoices), retry recoverable items, and notify impacted customers privately | [@owner] | [YYYY-MM-DD] | 100% of affected customers contacted; queue/drop counts reconciled | [Open / Ticket] |
```

#### 2. Customer Update (Status Page Draft — Safe to Review for Publishing)

```markdown
**Resolved: Outbound Email Delivery Disruption ([YYYY-MM-DD], [HH:MM–HH:MM UTC])**

Between [HH:MM UTC] and [HH:MM UTC] on [YYYY-MM-DD], a configuration error affecting our outbound email relay caused intermittent delivery failures and delayed messages for a subset of customers.

**Status and impact**
We [rolled back / corrected] the configuration and restored normal delivery at [HH:MM UTC]. Error rates and queue depth have returned to normal.

- **If you were affected:** [Choose verified status: "Affected messages queued during this window have been retried and delivered." / "Some messages sent during this window failed and require resending. Affected account owners have been notified directly by email."]
- **What you should do:** [e.g., "Check your outbound delivery log or bounce notifications for messages sent between HH:MM and HH:MM UTC on YYYY-MM-DD and resend any marked failed."]

**What we are doing to prevent recurrence**
We are moving our pre-deployment configuration validation into mandatory automated checks and adding automatic rollback safeguards before future changes reach production.

If you see any unexpected failures or need help reconciling affected messages, contact [support email / status page ticket link].
```

---

### Pre-Publish Checklist
- **Secret check:** Confirm whether the token behind `vm_live_94kX` needs rotation, and delete the prefix from the draft, chat threads, and revision history.
- **Reconcile facts:** Confirm from logs whether Vault reload and TLS rejection actually occurred; align internal Root Cause and Customer Update so external text never introduces unverified details.
- **Verify timestamps & counts:** Replace `EST` / unlabeled times with UTC, add the exact ISO date, and pull real delivery/bounce/drop totals (plus the status of the 14 invoices) before notifying customers privately.
- **Review gate:** Keep the Customer Update in a separate doc/ticket routed through Security + Support/Comms (and Legal if SLA/data-loss thresholds apply) before posting publicly.
