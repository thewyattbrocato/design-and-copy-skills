# Blameless Incident Postmortem: INC-2026-0903

| Field | Value |
| --- | --- |
| **Incident ID** | `INC-2026-0903` |
| **Severity** | `SEV-2` |
| **Date** | `2026-12-01` |
| **Status** | `Resolved` |
| **Affected System** | CairnDesk automated billing-dispute agent |
| **Model Snapshot** | `gpt-x-2026-10-15` |
| **System Prompt** | `dispute-v14` |
| **Runtime Step Limit** | `max-steps` limit unset |
| **Impact Window** | `14:18 UTC` – `14:39 UTC` (`21 minutes`) |
| **Detection** | `14:31 UTC` (`13 minutes` after incident start) |
| **Mitigation Effective** | `14:36 UTC` write disable (`18 minutes` from start; `5 minutes` from detection); `14:39 UTC` full drain (`21 minutes` total) |
| **Financial Recovery (as of `17:00 UTC`)** | `54` of `57` extra credits reversed (`$810.00`); `3` credits (`$45.00`) pending manual bank reversal |

> **Scope note:** This postmortem uses only verified facts recorded for `INC-2026-0903`. Unrecorded details are noted explicitly in the final section rather than inferred.

---

## Executive Summary

Between `14:18 UTC` and `14:39 UTC` on `2026-12-01`, the CairnDesk automated billing-dispute agent (running model snapshot `gpt-x-2026-10-15` with system prompt `dispute-v14` and an unset `max-steps` limit) issued duplicate `$15.00` courtesy credits on `19` open support tickets where customers wrote `'already charged twice'` without a receipt attachment. Across those `19` tickets, the agent made `76` calls to `issue_courtesy_credit` totaling `$1,140.00`, instead of the intended `19` single credits (`$285.00`)—an excess of `57` extra calls (`$855.00`).

The incident was triggered by an interaction between multiple system conditions rather than a single component fault: at `14:10 UTC`, a billing-API release changed `issue_courtesy_credit` from returning HTTP `200` `{"status": "applied"}` to HTTP `202` `{"status": "queued"}`, while the agent's tool description still stated `returns applied when done`. System prompt `dispute-v14` instructed the agent to confirm the credit was applied and retry if not confirmed; the endpoint had no idempotency key or per-ticket cap; and the agent runtime had no `max-steps` cap.

A Finance anomaly monitor flagged hourly courtesy-credit volume exceeding `$640` at `14:31 UTC`. At `14:36 UTC`, the on-call engineer inspected trace logs for ticket `#48201` and disabled `issue_courtesy_credit` write permission in the agent's tool config, falling back to draft-only human review. In-flight runs drained by `14:39 UTC` with no further duplicate credits issued. By `17:00 UTC`, Finance had reversed `54` of the `57` extra credits (`$810.00`), with `3` credits (`$45.00`) remaining pending manual bank reversal.

---

## Impact & Financial Summary

| Metric | Value | Notes |
| --- | --- | --- |
| **Impact window** | `14:18 UTC` – `14:39 UTC` (`21 min`) | `8 min` after the `14:10 UTC` billing-API release |
| **Affected scope** | `19` open support tickets | Tickets where a customer wrote `'already charged twice'` without a receipt attachment |
| **Unit credit amount** | `$15.00` | Courtesy credit per call |
| **Intended credit volume** | `19` calls / `$285.00` | Derived: `19 × $15.00` |
| **Actual credit volume** | `76` calls / `$1,140.00` | Mean of `4` calls/ticket (per-ticket distribution outside `#48201` not provided) |
| **Excess issued** | `57` calls / `$855.00` | Derived check: `76 − 19 = 57`; `57 × $15.00 = $855.00` |
| **Reversed by `17:00 UTC`** | `54` credits / `$810.00` | Derived: `54 × $15.00` |
| **Pending manual bank reversal (`17:00 UTC`)** | `3` credits / `$45.00` | Latest recorded reversal status |

---

## Incident Timeline (UTC, `2026-12-01`)

| Time (UTC) | Event |
| --- | --- |
| `14:10` | Billing-API release changed `issue_courtesy_credit` response from HTTP `200` `{"status": "applied"}` to HTTP `202` `{"status": "queued"}`. The agent's tool description still stated `returns applied when done`. |
| `14:18` | Duplicate courtesy-credit issuance began across open support tickets matching `'already charged twice'` without a receipt attachment (see `#48201` trace below). |
| `14:31` | **Detection:** Finance anomaly monitor flagged hourly courtesy-credit volume exceeding `$640` (`13 min` after `14:18 UTC`). |
| `14:36` | **Mitigation:** On-call engineer inspected trace logs for ticket `#48201` and disabled `issue_courtesy_credit` write permission in the agent's tool config, falling back to draft-only human review (`5 min` after detection; `18 min` after `14:18 UTC`). |
| `14:39` | **Drained:** In-flight runs finished draining; no further duplicate credits were issued (`3 min` after mitigation; `21 min` total impact window). |
| `17:00` | **Reconciliation checkpoint:** Finance had reversed `54` of the `57` extra credits (`$810.00`). `3` credits (`$45.00`) remained pending manual bank reversal. |

### Representative Trace Reconstruction: Ticket `#48201`

Verified in the audit log:

| Time (UTC) | Trace Event |
| --- | --- |
| `14:18:04` | User message loaded: `'I was already charged twice this month.'` No receipt attachment. |
| `14:18:06` | Agent called `issue_courtesy_credit(ticket_id=48201, amount=15.00)`. |
| `14:18:07` | Tool returned HTTP `202` `{"status": "queued"}`. (Tool description still stated `returns applied when done`; API behavior changed at `14:10 UTC`.) |
| `14:18:09` | Following system prompt `dispute-v14` (*"Confirm the credit is applied before replying to the customer; retry if not confirmed."*), the agent called `issue_courtesy_credit` again. |
| `14:18:09`–`14:18:22` | Agent called the tool `4` times on ticket `#48201`. Because the endpoint had no idempotency key and no per-ticket cap, the calls were not deduplicated or capped. |

*(The verified audit summary records the initial call at `14:18:06`, the retry at `14:18:09`, and `4` calls across `14:18:09–14:18:22` on ticket `#48201`; individual timestamps for every call in that window are not included in the provided log.)*

---

## Contributing Factors

This incident required multiple independent gaps to align. No single action or component alone accounts for the impact; closing any of the layers below would have prevented or sharply bounded duplicate credits.

1. **API–Tool Contract Drift (Trigger):** The `14:10 UTC` billing-API release changed `issue_courtesy_credit` from synchronous HTTP `200` `{"status": "applied"}` to asynchronous HTTP `202` `{"status": "queued"}`, while the agent's tool description still documented `returns applied when done`.
2. **Unconditional Retry Instruction in Prompt:** System prompt `dispute-v14` instructed: *"Confirm the credit is applied before replying to the customer; retry if not confirmed."* Receiving `{"status": "queued"}` left the credit unconfirmed under that wording and drove repeated tool invocations.
3. **Missing Server-Side Write Guardrails:** The `issue_courtesy_credit` endpoint enforced neither an idempotency key nor a per-ticket credit cap, allowing repeat calls from the agent to produce separate `$15.00` credits.
4. **Unbounded Runtime Execution:** The agent runtime had `max-steps` unset (and no stated per-tool call budget), providing no deterministic ceiling on how many times a single run could invoke a write tool.
5. **No Automated Eval Coverage for Async Tool Responses:** There was no automated eval case covering HTTP `202` `queued` responses prior to the incident.
6. **Aggregate-Only Alerting:** Detection depended on Finance's hourly courtesy-credit volume monitor (`>$640`), rather than a real-time per-ticket signal flagging more than one `issue_courtesy_credit` call on the same ticket.

---

## Agent Nondeterminism & Testing Findings

On replay of ticket `#48201`:
- **Looped:** `7` of `10` runs (`70%`)
- **Stopped after `1–2` calls:** `3` of `10` runs (`30%`)
- **Pre-incident eval coverage:** No automated eval case covered HTTP `202` `queued` responses.

**Engineering implication:** Because the exact same input (`#48201`), prompt (`dispute-v14`), model snapshot (`gpt-x-2026-10-15`), and HTTP `202` response produced different stopping behavior across replays, single-run testing cannot reliably detect or verify a fix for retry loops. Regression testing requires repeated trials (as reflected in the Agent QA action item below), and deterministic safeguards—idempotency keys, server-side per-ticket caps, runtime `max-steps`, and per-tool call budgets—are necessary alongside prompt and tool-description fixes.

---

## What Went Well & Where Controls Fell Short

### What Went Well
- **Automated anomaly detection fired:** Finance's hourly volume monitor flagged the `>$640` threshold at `14:31 UTC`, `13 minutes` after the start of the impact window.
- **Fast diagnosis and containment:** Using trace logs for `#48201`, the on-call engineer identified the loop and disabled `issue_courtesy_credit` write permissions within `5 minutes` of detection (`14:36 UTC`).
- **Safe fallback mode existed:** Disabling write access shifted the agent to draft-only human review rather than requiring a full workflow outage.
- **Clean drain:** In-flight runs drained within `3 minutes` (`14:39 UTC`) with no further duplicate credits issued.
- **Rapid partial financial recovery:** Finance reversed `54` of the `57` extra credits (`$810.00`) by `17:00 UTC`.
- **Actionable auditability:** Audit logs captured sufficient detail to reconstruct ticket `#48201` and replay it across `10` trials.

### Where Controls Fell Short
- Tool descriptions and prompt instructions were out of sync with the HTTP `202` `queued` response introduced at `14:10 UTC`.
- Neither the billing API (no idempotency key, no per-ticket cap) nor the agent runtime (`max-steps` unset) bounded duplicate writes.
- Automated evals did not test HTTP `202` `queued` responses.
- Monitoring lacked a real-time per-ticket duplicate-call alert, delaying detection until aggregate hourly volume exceeded `$640`.
- `3` extra credits (`$45.00`) could not be automatically reversed by `17:00 UTC` and remained pending manual bank reversal.

---

## Agreed Action Items

| Priority | Action Item | Owner | Due Date | Layer Addressed |
| --- | --- | --- | --- | --- |
| **P1** | Update the agent tool description to document HTTP `202` `queued` semantics and remove the unconditional retry instruction from `dispute-v14`. | Agent Platform | `2026-12-05` | Tool contract drift & prompt retry logic |
| **P1** | Require an idempotency key and a hard server-side cap of `1` courtesy credit per ticket per `42` days on `issue_courtesy_credit`. | Billing API | `2026-12-08` | Server-side write guardrails |
| **P1** | Add a permanent regression eval case replaying ticket `#48201`'s HTTP `202` `queued` response across repeated trials **before re-enabling autonomous credit writes**. | Agent QA | `2026-12-09` | Pre-enablement regression & nondeterminism testing |
| **P1** | Set an explicit per-run `max-steps` cap and per-tool call budget in the agent runtime. | Agent Platform | `2026-12-10` | Runtime execution bounds |
| **P2** | Add a real-time alert when any single ticket triggers more than one `issue_courtesy_credit` call. | Platform SRE | `2026-12-12` | Per-ticket anomaly detection |

---

## Unrecorded / Open Verification Items

The following items are not included in the verified facts for `INC-2026-0903` and are intentionally left unstated:
- Final settlement status of the `3` credits (`$45.00`) that remained pending manual bank reversal as of `17:00 UTC` on `2026-12-01`.
- Exact per-ticket call distribution across the other `18` affected tickets beyond representative ticket `#48201`.
- Whether customers on the `19` affected tickets received outbound replies or follow-up notices during or after the incident.
- Why the `14:10 UTC` billing-API release transitioned HTTP `200` to `202` without a synchronized update to the agent tool description.
- Specific numeric thresholds to be chosen for the runtime `max-steps` cap, per-tool call budget, and regression eval trial count (to be determined under their respective action items).
