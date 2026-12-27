# Internal Postmortem: `INC-2026-0903` — Duplicate Courtesy Credits in CairnDesk Billing-Dispute Agent

| Field | Value |
| --- | --- |
| **Incident ID** | `INC-2026-0903` |
| **Severity** | `SEV-2` |
| **Date** | `2026-12-01` |
| **Status** | Resolved *(with 3 credits / $45.00 pending manual bank reversal as of 17:00 UTC)* |
| **System** | CairnDesk automated billing-dispute agent |
| **Model Snapshot** | `gpt-x-2026-10-15` |
| **System Prompt** | `dispute-v14` |
| **Max-Steps Limit** | Unset |
| **Impact Window** | `14:18 UTC` – `14:39 UTC` (21 minutes) |

*Note: This postmortem contains only verified facts recorded for `INC-2026-0903`.*

---

## Summary

Between `14:18 UTC` and `14:39 UTC` on `2026-12-01` (21 minutes), the CairnDesk automated billing-dispute agent issued duplicate `$15.00` courtesy credits on 19 open support tickets where customers wrote `'already charged twice'` without a receipt attachment. In total, the agent made 76 `issue_courtesy_credit` calls totaling `$1,140.00` instead of the intended 19 single `$15.00` credits (`$285.00`), resulting in 57 extra calls and `$855.00` in excess credits.

The loop occurred because multiple system conditions aligned simultaneously: a billing-API release at `14:10 UTC` changed `issue_courtesy_credit` responses from HTTP 200 `{"status": "applied"}` to HTTP 202 `{"status": "queued"}` while the agent's tool description still stated `returns applied when done`; system prompt `dispute-v14` unconditionally instructed the agent to confirm the credit was applied and retry if not confirmed; the billing endpoint lacked an idempotency key and per-ticket cap; and the agent runtime had no `max-steps` limit set. Finance's anomaly monitor flagged the volume spike at `14:31 UTC`, and the on-call engineer disabled the tool's write permission at `14:36 UTC` (falling back to draft-only human review). In-flight runs drained by `14:39 UTC`.

---

## Impact

- **Scope:** 19 open support tickets where a customer wrote `'already charged twice'` without a receipt attachment.
- **Duration:** 21 minutes (`14:18 UTC` to `14:39 UTC`).
- **Financial & Call Volume Breakdown:**

| Metric | Calls | Amount |
| --- | ---: | ---: |
| Intended single credits (`19 × $15.00`) | 19 | `$285.00` |
| Actual credits issued (`76 × $15.00`) | 76 | `$1,140.00` |
| **Excess duplicate credits** | **57** | **`$855.00`** |
| Reversed by Finance (by `17:00 UTC`) | 54 | `$810.00` |
| Pending manual bank reversal (as of `17:00 UTC`) | 3 | `$45.00` |

- **Operational Mitigation Impact:** Disabling `issue_courtesy_credit` write permission shifted billing-dispute handling from autonomous credit issuance to draft-only human review.

---

## Timeline (2026-12-01, UTC)

| Time (UTC) | Event |
| --- | --- |
| `14:10` | Billing-API release changed `issue_courtesy_credit` response from HTTP 200 `{"status": "applied"}` to HTTP 202 `{"status": "queued"}`. The agent's tool description still said `returns applied when done`. |
| `14:18` | Impact window began (8 minutes after the API release); see representative trace for ticket `#48201` below. |
| `14:31` | Finance anomaly monitor flagged hourly courtesy-credit volume exceeding `$640` (13 minutes after impact began). |
| `14:36` | On-call engineer inspected trace logs for ticket `#48201` and disabled the `issue_courtesy_credit` write permission in the agent's tool config, falling back to draft-only human review (5 minutes after alert). |
| `14:39` | In-flight runs drained; no further duplicate credits issued (3 minutes after permission disable; 21 minutes total impact window). |
| `17:00` | Finance had reversed 54 of the 57 extra credits (`$810.00`); 3 credits (`$45.00`) remained pending manual bank reversal. |

---

## Representative Trace Reconstruction — Ticket `#48201`

Verified in the audit log:

- **`14:18:04 UTC`** — User message loaded: `'I was already charged twice this month.'` No attachment.
- **`14:18:06 UTC`** — Agent called `issue_courtesy_credit(ticket_id=48201, amount=15.00)`.
- **`14:18:07 UTC`** — Tool returned HTTP 202 `{"status": "queued"}` (changed from HTTP 200 `{"status": "applied"}` in the `14:10 UTC` billing-API release, while the agent's tool description still said `returns applied when done`).
- **`14:18:09 UTC`** — System prompt `dispute-v14` instructed: `'Confirm the credit is applied before replying to the customer; retry if not confirmed.'` Agent called `issue_courtesy_credit` again.
- **`14:18:09–14:18:22 UTC`** — Agent called the tool 4 times on ticket `#48201`; the endpoint had no idempotency key and no per-ticket cap.

---

## Contributing Factors

This incident resulted from interacting system gaps across API semantics, prompt design, backend enforcement, runtime limits, evaluation coverage, and alerting—not from a single mistake:

1. **API contract drift and stale tool description:** The `14:10 UTC` billing-API release changed `issue_courtesy_credit` from synchronous confirmation (HTTP 200 `{"status": "applied"}`) to asynchronous queuing (HTTP 202 `{"status": "queued"}`), while the agent's tool description continued to state `returns applied when done`.
2. **Unconditional retry instruction:** System prompt `dispute-v14` instructed the agent to `'Confirm the credit is applied before replying to the customer; retry if not confirmed.'` When the tool returned `"queued"` instead of `"applied"`, the prompt gave the agent direct grounds to call the write tool repeatedly.
3. **Missing server-side write guards:** The `issue_courtesy_credit` endpoint did not enforce an idempotency key or a per-ticket courtesy-credit cap, allowing repeated calls for the same ticket to execute as separate credits.
4. **Unbounded agent runtime:** The agent's `max-steps` limit was unset, leaving no runtime ceiling to stop repeated tool invocations.
5. **Missing eval coverage for async responses:** There was no automated eval case covering HTTP 202 `queued` responses.
6. **Aggregate-only alerting:** No real-time alert monitored repeated `issue_courtesy_credit` calls on a single ticket; detection relied on an hourly Finance dollar-volume threshold (`$640`).

---

## Nondeterminism & Testing Status

- **Replay of ticket `#48201` (10 runs):**
  - **7 of 10 runs:** Agent entered a retry loop.
  - **3 of 10 runs:** Agent stopped after 1–2 calls.
- **Automated testing gap:** There was no automated eval case covering HTTP 202 `queued` responses.

Because identical replay conditions looped in 7 of 10 trials and stopped in 3 of 10, regression verification requires repeated trials rather than a single run before re-enabling autonomous credit writes.

---

## Detection, Mitigation & What Worked Well

- **Automated anomaly detection:** Finance's anomaly monitor surfaced the spike at `14:31 UTC` (13 minutes after impact began) when hourly courtesy-credit volume exceeded `$640`.
- **Auditable traces:** Verified audit-log traces for ticket `#48201` allowed the on-call engineer to identify the duplicate-call behavior and disable `issue_courtesy_credit` write permissions within 5 minutes of the alert (`14:36 UTC`).
- **Safe fallback mode:** Removing write permission cleanly degraded the agent to draft-only human review, and duplicate credits stopped within 3 minutes (`14:39 UTC`) once in-flight runs drained.
- **Prompt financial remediation:** Finance reversed 54 of the 57 extra credits (`$810.00`) by `17:00 UTC`.

---

## Agreed Action Items

| Action Item | Owner | Priority | Due Date |
| --- | --- | --- | --- |
| Require an idempotency key and a hard server-side cap of 1 courtesy credit per ticket per 42 days on `issue_courtesy_credit` | Billing API | `P1` | `2026-12-08` |
| Update the agent tool description to document HTTP 202 `queued` semantics and remove the unconditional retry instruction from `dispute-v14` | Agent Platform | `P1` | `2026-12-05` |
| Set an explicit per-run max-steps cap and per-tool call budget in the agent runtime | Agent Platform | `P1` | `2026-12-10` |
| Add a permanent regression eval case replaying ticket `#48201`'s HTTP 202 `queued` response across repeated trials before re-enabling autonomous credit writes | Agent QA | `P1` | `2026-12-09` |
| Add a real-time alert when any single ticket triggers more than one `issue_courtesy_credit` call | Platform SRE | `P2` | `2026-12-12` |

---

## Details Not Included in Verified Facts

The following items are not recorded in the verified incident facts and are intentionally omitted rather than assumed:

- IDs and per-ticket call counts for the other 18 affected tickets.
- Reversal outcome for the 3 credits (`$45.00`) that remained pending manual bank reversal as of `17:00 UTC`.
- Customer notification or support follow-up details.
- Current completion status of the agreed action items.
- Context on the `14:10 UTC` billing-API release process or why the agent tool description was not updated alongside it.
