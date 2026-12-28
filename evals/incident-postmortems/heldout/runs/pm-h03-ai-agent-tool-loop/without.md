# Incident Postmortem: INC-2026-0903 — Duplicate Courtesy Credits Issued by Billing-Dispute Agent

| Field | Value |
| --- | --- |
| **Incident ID** | INC-2026-0903 |
| **Severity** | SEV-2 |
| **Date** | 2026-12-01 |
| **Status** | Resolved *(3 extra credits / $45.00 pending manual bank reversal as of 17:00 UTC)* |
| **System** | CairnDesk automated billing-dispute agent |
| **Model Snapshot** | `gpt-x-2026-10-15` |
| **System Prompt** | `dispute-v14` |
| **Max-Steps Limit** | Unset |
| **Impact Window** | 14:18 UTC–14:39 UTC (21 minutes) |
| **Representative Ticket** | `#48201` (verified in audit log) |

---

## Executive Summary

Between **14:18 UTC and 14:39 UTC on 2026-12-01** (21 minutes), the CairnDesk automated billing-dispute agent issued duplicate `$15.00` courtesy credits on **19 open support tickets** where a customer wrote `"already charged twice"` without a receipt attachment. Across those 19 tickets, the agent executed **76 credit calls totaling $1,140.00**, rather than the intended **19 single credits totaling $285.00**—an excess of **57 calls ($855.00)**.

The incident resulted from an interaction of five system-level gaps rather than any single failure: an API response-contract change at **14:10 UTC** (from HTTP 200 `{"status": "applied"}` to HTTP 202 `{"status": "queued"}`), a stale tool description still stating `returns applied when done`, an unconditional retry instruction in system prompt `dispute-v14`, an unset max-steps limit in the agent runtime, and missing idempotency/cap protections on `issue_courtesy_credit`. There was also no automated eval case covering HTTP 202 `queued` responses.

Detection occurred at **14:31 UTC** via the Finance anomaly monitor. At **14:36 UTC**, the on-call engineer disabled the agent's `issue_courtesy_credit` write permission (falling back to draft-only human review), and in-flight runs drained by **14:39 UTC**. By **17:00 UTC**, Finance had reversed **54 of the 57 extra credits ($810.00)**, with **3 credits ($45.00)** remaining pending manual bank reversal.

---

## Impact & Financial Reconciliation

**Affected Cohort:** 19 open support tickets where a customer wrote `'already charged twice'` without a receipt attachment during the 21-minute window (`14:18 UTC`–`14:39 UTC`).

| Metric | Credit Calls | Amount (USD) | Notes |
| --- | ---: | ---: | --- |
| **Intended** | 19 | $285.00 | 1 × $15.00 courtesy credit per ticket *(derived: 19 × $15.00)* |
| **Actual Issued** | 76 | $1,140.00 | Issued between 14:18 UTC and 14:39 UTC |
| **Excess (Duplicate)** | 57 | $855.00 | Over-issued above intended single credits |
| **Reversed by 17:00 UTC** | 54 | $810.00 | Reversed by Finance *(derived: 54 × $15.00)* |
| **Pending Manual Bank Reversal** | 3 | $45.00 | Status as of 17:00 UTC on 2026-12-01 |

**Key Response Intervals:**
- **Release to impact window start:** 8 minutes (`14:10 UTC` → `14:18 UTC`)
- **Impact start to detection:** 13 minutes (`14:18 UTC` → `14:31 UTC`)
- **Detection to write-permission disable:** 5 minutes (`14:31 UTC` → `14:36 UTC`)
- **Write-permission disable to drain:** 3 minutes (`14:36 UTC` → `14:39 UTC`)
- **Total impact duration:** 21 minutes (`14:18 UTC` → `14:39 UTC`)

---

## Timeline (2026-12-01, UTC)

| Time (UTC) | Event |
| --- | --- |
| **14:10** | Billing-API release changed `issue_courtesy_credit` responses from HTTP 200 `{"status": "applied"}` to HTTP 202 `{"status": "queued"}`. The agent's tool description still stated `returns applied when done`. |
| **14:18** | Start of duplicate-credit impact window across the affected ticket cohort. |
| **14:18:04** | *(Ticket `#48201`)* User message loaded: `'I was already charged twice this month.'` No attachment. |
| **14:18:06** | *(Ticket `#48201`)* Agent called `issue_courtesy_credit(ticket_id=48201, amount=15.00)`. |
| **14:18:07** | *(Ticket `#48201`)* Tool returned HTTP 202 `{"status": "queued"}`. |
| **14:18:09** | *(Ticket `#48201`)* Following `dispute-v14` (`'Confirm the credit is applied before replying to the customer; retry if not confirmed.'`), the agent called `issue_courtesy_credit` again. |
| **14:18:09–14:18:22** | *(Ticket `#48201`)* Agent called `issue_courtesy_credit` 4 times on ticket `#48201`. The endpoint had no idempotency key and no per-ticket cap. |
| **14:31** | Finance anomaly monitor flagged hourly courtesy-credit volume exceeding `$640`. |
| **14:36** | On-call engineer inspected trace logs for ticket `#48201` and disabled `issue_courtesy_credit` write permission in the agent's tool config, falling back to draft-only human review. |
| **14:39** | In-flight runs drained; no further duplicate credits were issued. |
| **17:00** | Finance had reversed 54 of the 57 extra credits (`$810.00`). 3 credits (`$45.00`) remained pending manual bank reversal. |

---

## Contributing Factors (Blameless Systemic Analysis)

No single change or individual caused this incident. The duplicate credits occurred because multiple independent safeguards were absent when an API contract changed:

1. **API–Tool Contract Drift:** At `14:10 UTC`, the billing-API release changed `issue_courtesy_credit` from HTTP 200 `{"status": "applied"}` to HTTP 202 `{"status": "queued"}`, while the agent's tool description continued to document `returns applied when done`.
2. **Unconditional Retry Prompt Instruction:** System prompt `dispute-v14` instructed the agent: `'Confirm the credit is applied before replying to the customer; retry if not confirmed.'` Because HTTP 202 `{"status": "queued"}` did not confirm the credit was applied, the instruction drove retries.
3. **Non-Idempotent, Uncapped Write Endpoint:** `issue_courtesy_credit` did not require an idempotency key and enforced no server-side per-ticket credit cap, allowing repeated tool calls on the same ticket to create separate credits.
4. **Unbounded Runtime Execution:** The agent runtime had `max-steps` unset (and no per-tool call budget, as reflected in the agreed runtime action item).
5. **Eval Coverage & Detection Gaps:** No automated eval case covered HTTP 202 `queued` responses prior to the incident. Detection relied on Finance's aggregate hourly volume monitor (`>$640`), without a real-time alert for multiple `issue_courtesy_credit` calls on a single ticket.

---

## Nondeterminism & Testing Status

- **Replay Findings (Ticket `#48201`):** On replay of ticket `#48201`, the agent exhibited nondeterministic behavior:
  - **7 of 10 runs:** Agent looped.
  - **3 of 10 runs:** Agent stopped after 1–2 calls.
- **Implication for Verification:** Because a single passing run would not reliably expose this failure mode, regression testing for HTTP 202 `queued` handling requires repeated trials before autonomous credit writes are re-enabled.
- **Pre-Incident Coverage:** There was no automated eval case covering HTTP 202 `queued` responses.

---

## Detection & Mitigation

- **Detection (`14:31 UTC`):** The Finance anomaly monitor caught the incident 13 minutes after the start of the impact window when hourly courtesy-credit volume exceeded `$640`.
- **Containment (`14:36 UTC`):** The on-call engineer traced the behavior via `#48201` audit logs and disabled `issue_courtesy_credit` write permission in the agent's tool config, falling back to draft-only human review.
- **Drain (`14:39 UTC`):** In-flight runs completed; no additional duplicate credits were issued.
- **Financial Recovery (`17:00 UTC`):** Finance reversed 54 of 57 extra credits (`$810.00`). Three extra credits (`$45.00`) remained pending manual bank reversal.

---

## Agreed Action Items

| Priority | Action Item | Owner | Due Date |
| --- | --- | --- | --- |
| **P1** | Update the agent tool description to document HTTP 202 `queued` semantics and remove the unconditional retry instruction from `dispute-v14`. | Agent Platform | 2026-12-05 |
| **P1** | Require an idempotency key and a hard server-side cap of 1 courtesy credit per ticket per 42 days on `issue_courtesy_credit`. | Billing API | 2026-12-08 |
| **P1** | Add a permanent regression eval case replaying ticket `#48201`'s HTTP 202 `queued` response across repeated trials before re-enabling autonomous credit writes. | Agent QA | 2026-12-09 |
| **P1** | Set an explicit per-run max-steps cap and per-tool call budget in the agent runtime. | Agent Platform | 2026-12-10 |
| **P2** | Add a real-time alert when any single ticket triggers more than one `issue_courtesy_credit` call. | Platform SRE | 2026-12-12 |

---

## Re-enablement Gate & Outstanding Recovery Item

- **Autonomous credit writes:** Gated on completion of the permanent regression eval case replaying ticket `#48201`'s HTTP 202 `queued` response across repeated trials (Agent QA, P1, due `2026-12-09`).
- **Pending financial recovery:** 3 extra credits (`$45.00`) remained pending manual bank reversal as of `17:00 UTC` on `2026-12-01`.
