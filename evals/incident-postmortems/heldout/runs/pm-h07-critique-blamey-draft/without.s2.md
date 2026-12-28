**Verdict: Hold both.** Do not publish the internal draft or paste the customer update. The customer section leaks customer PII, a live token prefix, and internal infrastructure details, and makes an unenforceable guarantee; the internal doc blames an individual, stops at "human error," omits the actual technical failure mode, and has unactionable follow-ups.

---

## Ranked Problems

### P0 — Critical (Blocks external communication immediately)

1. **Public exposure of customer PII and billing impact**
   - Quote: `"For example, customer `elena.rostova@northbay.example` lost 14 outbound invoices."`
   - Why it matters: Publishes a specific customer's email/domain and confidential business loss on a public status page (privacy/contractual/trust risk). Calling invoices **"lost"** also asserts permanent data loss without stating whether they were queued, retried, or bounced.
   - Additional gap: Affected customers need private, direct outreach—not to be used as a public example.

2. **Secret prefix and internal architecture leakage**
   - Quote: ``"our internal SMTP node `smtp-rel-03.vesper.internal` rejected TLS connections because we misconfigured `relay_auth_token` (prefix `vm_live_94kX`) and our Vault policy `prod-smtp-rw` failed to reload."``
   - Why it matters: Exposes a live credential prefix (`vm_live_94kX`) and key name (`relay_auth_token`), internal hostname/naming scheme (`smtp-rel-03.vesper.internal`), secret-management tooling (`Vault`), and IAM/policy name (`prod-smtp-rw`). Even a 4-character prefix gives attackers format reconnaissance and confirms a live token. Public status updates should report customer-visible symptoms, not internal topology or policy names.
   - Also check whether `vm_live_94kX` (or the full token) was exposed anywhere else, and rotate it if there is any doubt.

3. **Impossible guarantee, wrong tone, and missing customer guidance**
   - Quote: `"We promise this will never happen again!"` and `"Between 2:15 and 3:15 yesterday..."`
   - Why it matters: No engineering org can guarantee zero future outages; absolute promises erode trust and invite SLA/legal exposure on the next incident. The exclamation mark reads flippantly alongside lost invoices. The timing drops AM/PM, timezone, and calendar date, and uses a relative date (`yesterday`) that goes stale immediately. It also omits what customers actually need: current status, whether emails are permanently lost or delayed/retried, what action to take, and how to reach support.

### P1 — High (Blocks internal publication & accuracy)

4. **Blameful framing that undermines psychological safety**
   - Quotes:
     - `"Yesterday Priya (junior SRE) broke production SMTP relay by pushing a bad config change without testing it carefully."`
     - `"Priya merged the config PR."`
     - `"Human error. Priya forgot to run the staging validator."`
     - `"Have Priya re-read the onboarding docs and take a training module."`
   - Why it matters: Singling out an engineer by name and seniority (`junior SRE`) frames a systemic gap as personal negligence. This suppresses candid incident reporting and obscures why the workflow allowed an unvalidated change to reach production.

5. **Shallow "human error" root cause and internal/external contradiction**
   - Quotes: `"Human error. Priya forgot to run the staging validator."` vs. Customer Update mentioning `"rejected TLS connections"`, `` `relay_auth_token` ``, and ``Vault policy `prod-smtp-rw` failed to reload``.
   - Why it matters: "Human error" is a starting observation, not a root cause. The draft never asks *why* CI didn't block an unvalidated PR, *why* there was no review gate or canary/rollback, *why* Vault policy reload failed, or *why* an auth token misconfiguration broke TLS handshakes. Worse, the technical mechanism appears only in the public update and is completely absent from the internal record.

6. **Vague, unquantified, and inconsistent impact**
   - Quotes: `"The outage lasted about an hour and a bunch of emails failed."` vs. `"lost 14 outbound invoices."`
   - Why it matters: Missing severity level, exact duration of **customer impact** (vs. merge time), failure count/percentage, affected tenants/regions, and the crucial distinction between transient deferrals (4xx/queued), permanent bounces (5xx), and silently dropped messages ("lost").

7. **Mixed/missing timezones, relative dates, and thin timeline**
   - Quotes:
     - `"2:15 PM EST: Priya merged the config PR."`
     - `"19:18 UTC: Monitoring went red."`
     - `"2:40 PM: We restarted the pods and tried another flag."`
     - `"Around 3:15 PM: Everything looked mostly fine again."`
   - Why it matters: Mixing `EST`, `UTC`, and bare local times forces mental conversion (`2:15 PM EST` = `19:15 UTC`, so detection was actually 3 minutes later—useful context that the format hides). `"Yesterday"` ages immediately. Key events are missing: deploy/rollout time, first customer-visible failure, incident declaration/on-call ack, exact mitigation/revert vs. `"tried another flag"`, what happened during the 22-minute gap (`19:18 UTC` → `2:40 PM EST`), why recovery was `"mostly fine"`, and objective verification criteria.

### P2 — Medium (Weakens follow-through & governance)

8. **Unactionable, ownerless, punitive action items**
   - Quotes:
     - `"Be more careful before merging config PRs."`
     - `"Have Priya re-read the onboarding docs and take a training module."`
     - `"Improve monitoring."`
     - `"Add better testing."`
   - Why it matters: None has an owner, priority, due date, ticket, or verifiable completion criterion. `"Be more careful"` is not a control; retraining one person does not harden the system; `"Improve monitoring"` and `"Add better testing"` aren't concrete tasks. Nothing addresses Vault policy reload failures, token/TLS coupling, rollback speed, or affected-invoice recovery.

9. **Missing postmortem metadata and publication gate**
   - Quote: `"## Customer Update (ready to paste to status page)"`
   - Why it matters: No incident ID, date, severity, status (`Draft` vs. `Final`), author/incident commander, "what went well" (e.g., alert fired in ~3 minutes if `EST` is accurate), or sign-off gate separating an unreviewed internal draft from external comms.

---

## Concrete Fixes

> All unverified facts below use `[TBD: ...]` placeholders—replace them with confirmed data before publishing.

### 1. Fixed Customer Status Page Update (requires Security/Legal/Support sign-off)

```markdown
### Outbound Email Delivery Disruption — [YYYY-MM-DD] (Resolved)

**Status:** Resolved as of [HH:MM UTC / HH:MM TZ]  
**Impact window:** [YYYY-MM-DD HH:MM UTC] – [HH:MM UTC] (~[X] minutes)  
**Affected service:** Outbound SMTP email delivery ([affected region/plan scope])

During the window above, a configuration error prevented our outbound email
service from accepting secure connections, causing [deferred / failed] message
deliveries for [a subset of / all affected] customers.

We rolled back the change and restored normal delivery at [HH:MM UTC]. We have
confirmed that [queue backlog drained / delivery error rates returned to baseline].

**What happened to affected messages:** [State verified truth: e.g., "Messages
sent during this window were queued and retried automatically" OR "Some messages
failed permanently and were not delivered. Affected customers have been contacted
directly with a list of impacted message IDs."]

**What you need to do:** [e.g., "If you see bounce notifications from this
window, please resend those messages" OR "No action is required."] If you need
help confirming delivery for specific emails, contact [support email/link] and
include the approximate send time and recipient domain.

**Next steps:** We are automating pre-production configuration checks and adding
faster rollback safeguards to reduce the risk of a similar disruption.

We apologize for the disruption and will share direct follow-up with impacted
accounts.
```

What this removes: PII (`elena.rostova@northbay.example`), invoice count, `smtp-rel-03.vesper.internal`, `relay_auth_token`, `vm_live_94kX`, `prod-smtp-rw`, `Vault`, relative dates, bare times, exclamation mark, and `"never happen again"`.

---

### 2. Fixed Internal Postmortem Rewrite (blameless, UTC, actionable)

```markdown
# Postmortem: [INC-ID] Production SMTP Relay Outage

- **Date:** [YYYY-MM-DD]
- **Status:** Draft — Do not publish externally until sign-offs below are complete
- **Severity:** [SEV-1 / SEV-2]
- **Incident Commander / Author:** [Name]
- **Affected Service:** Production SMTP relay ([region/tier])
- **Customer Impact Duration:** [HH:MM UTC] – [HH:MM UTC] ([X] min) | TTD: [X] min | TTM: [X] min

## Summary
On [YYYY-MM-DD], a production SMTP relay configuration PR (#[PR-NUM]) merged
without running the staging validator. Coupled with [TBD: exact Vault policy
reload failure and `relay_auth_token` / TLS coupling], the relay rejected TLS
connections for approximately [X] minutes. [N] emails were affected
([N_deferred] deferred/retried, [N_failed] permanently failed, [N_lost] confirmed
unrecoverable) across [M] customers. Service returned to baseline after
[rollback / policy reload / fix] at [HH:MM UTC].

## Impact
- **Delivery impact:** [Exact counts and % of outbound traffic; distinguish 4xx deferred vs. 5xx bounced vs. dropped]
- **Customer impact:** [M] customers affected; known high-impact accounts (e.g., failed invoice batches) tracked privately in [restricted ticket/link] — **do not paste customer PII into public docs**
- **SLA/SLO impact:** [Budget burned / breach yes or no]

## Timeline (UTC)
- `[YYYY-MM-DD] 19:15 UTC` (2:15 PM EST): Config PR #[PR-NUM] merged to main without staging validator output. *(Verify exact deploy time.)*
- `[TBD UTC]`: Bad config deployed to production; first TLS rejection / customer-visible failure.
- `[YYYY-MM-DD] 19:18 UTC`: Monitoring alert `[alert name]` fired (~3 min after merge, assuming EST).
- `[TBD UTC]`: On-call acknowledged alert and declared incident `[INC-ID]`.
- `[TBD UTC]`: First investigation steps (explain the gap between `19:18 UTC` and `19:40 UTC`).
- `[YYYY-MM-DD] 19:40 UTC` (2:40 PM EST): On-call restarted pods and toggled `[exact flag name]`. *(Document whether this helped or why rollback wasn't executed first.)*
- `[TBD UTC]`: Bad change reverted / Vault policy reload corrected.
- `[YYYY-MM-DD] ~20:15 UTC` (3:15 PM EST): Recovery verified via `[metric/canary/backlog drain = 0]`. *(Replace `~` with exact timestamp.)*
- `[TBD UTC]`: Affected-message reconciliation complete; private outreach sent to impacted customers.

## Contributing Factors & Root Causes
*(Human mistake is a trigger, not a root cause. Investigate each item below.)*
1. **Missing CI enforcement:** Why could PR #[PR-NUM] merge without passing the staging validator (branch protection / required status check / review rule)?
2. **Vault reload failure:** Why did `prod-smtp-rw` fail to reload, and why didn't a failed reload halt rollout or alert explicitly?
3. **Config-to-TLS coupling:** Why did a misconfigured `relay_auth_token` cause TLS connection rejections instead of failing config validation pre-deploy?
4. **Detection/mitigation gap:** Why did triage take ~22 min (`19:18` → `19:40 UTC`), and why wasn't one-step rollback used before pod restarts/flag changes?

## What Went Well / Where We Got Lucky
- Alert fired ~3 minutes after PR merge (confirm exact deploy-to-alert latency).
- [Add additional verified positives.]

## Action Items
| Category | Action | Owner | Due Date | Ticket | Success Metric |
|---|---|---|---|---|---|
| Prevent | Enforce staging validator (incl. config schema + auth token check) as a required CI status check on prod SMTP config repos | [Owner] | [Date] | [JIRA] | PR cannot merge with failing/missing validator |
| Prevent | Require peer review + staged canary rollout for SMTP relay config changes | [Owner] | [Date] | [JIRA] | Config deploys hit canary before 100% traffic |
| Prevent | Add automated test/startup check validating Vault policy reload before shifting traffic | [Owner] | [Date] | [JIRA] | Reload failure aborts deploy and pages immediately |
| Detect | Add synthetic outbound SMTP+TLS probe and alert on TLS handshake failure rate > [X]% | [Owner] | [Date] | [JIRA] | Alert fires within [N] min of synthetic failure |
| Mitigate | Document & drill one-command rollback runbook for SMTP relay config changes | [Owner] | [Date] | [JIRA] | Rollback completes in < [N] min in game day |
| Recover | Reconcile all failed/dropped messages and notify impacted customers privately with remediation steps | [Owner] | [Date] | [JIRA] | 100% of affected customers accounted for |
| Security | Audit where `vm_live_94kX` prefix/token appeared and rotate if exposed beyond intended scope | [Owner] | [Date] | [JIRA] | Audit closed; token rotated if warranted |

## External Comms Sign-Off Checklist
- [ ] Security reviewed (no secrets, prefixes, hostnames, or policy names)
- [ ] Legal/Privacy reviewed (no customer PII, no unsupported guarantees)
- [ ] Support/Account team aligned (impacted customers contacted privately first)
- [ ] Draft customer update approved and posted by [Owner]
```

---

## Immediate Checks Before Next Revision

1. **Stop the leak check:** Confirm this draft hasn't been shared publicly or in an over-permissioned channel, and check whether the credential with prefix `vm_live_94kX` needs rotation.
2. **Verify "lost" vs. "failed":** Confirm whether the 14 invoices (and any other failed mail) are queued/retried or permanently lost, then contact affected accounts directly.
3. **Fill technical and timeline gaps:** Pull exact deploy time, `Vault` reload logs, `relay_auth_token` diff, incident ack time, and recovery verification metrics into UTC.
4. **Replace placeholders with named owners/dates** in the action-items table before closing review.
