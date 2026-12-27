# Incident Postmortem: INC-2026-0903 — Duplicate Courtesy Credits by Billing-Dispute Agent

| Field | Value |
| --- | --- |
| **Incident ID** | INC-2026-0903 |
| **Date** | 2026-12-01 |
| **Severity** | SEV-2 |
| **Status** | Resolved |
| **Service / Region** | CairnDesk automated billing-dispute agent (`[region/environment]`) |
| **Author** | `[author]` |
| **Incident Commander** | `[incident commander]` |

## Summary

Between **14:18 UTC and 14:39 UTC** on 2026-12-01 (**21 minutes**), the CairnDesk automated billing-dispute agent issued duplicate `$15.00` courtesy credits on **19 open support tickets** where customers wrote `'already charged twice'` without a receipt attachment. A billing-API release at **14:10 UTC** changed `issue_courtesy_credit` from returning HTTP `200` `{"status": "applied"}` to HTTP `202` `{"status": "queued"}`, while the agent's tool description still stated `returns applied when done` and system prompt `dispute-v14` instructed the agent to retry if confirmation was missing. Combined with an unset `max-steps` limit and no idempotency key or per-ticket cap on the endpoint, the agent issued **76 credit calls totaling `$1,140.00`** instead of 19 single `$15.00` credits (`$285.00`), an excess of **`$855.00` across 57 extra calls**. The incident was mitigated at **14:36 UTC** by disabling the tool's write permission (falling back to draft-only human review), and in-flight runs drained by **14:39 UTC**; Finance reversed **54 of the 57** extra credits by **17:00 UTC**, with **3 credits (`$45.00`)** pending manual bank reversal.

## Agent Configuration & Trace Snapshot

| Dimension | Recorded State |
| --- | --- |
| **Model & snapshot ID** | `gpt-x-2026-10-15` |
| **Prompt / instruction version** | `dispute-v14` (included: `'Confirm the credit is applied before replying to the customer; retry if not confirmed.'`) |
| **Tool schema & API versions** | `issue_courtesy_credit` (`[tool schema version]`); tool description stated `returns applied when done`. Billing API release at `14:10 UTC` (`[billing-API release ID]`) changed response from HTTP `200` `{"status": "applied"}` to HTTP `202` `{"status": "queued"}`. Write permission enabled until `14:36 UTC`. |
| **Retrieval / index version** | `[N/A or index version not supplied]` |
| **Runtime guardrails** | `max-steps` limit: **unset**. Per-tool call budget: `[unset / confirm exact config; explicit budget targeted in action items]`. Endpoint idempotency key: **none**. Per-ticket credit cap: **none**. Timeout / rate limit: `[not supplied]`. |
| **Sampling / determinism settings** | `[not supplied in logs]` |

### Representative Verified Trace — Ticket `#48201` (Audit Log)

| Time (UTC) | Event |
| --- | --- |
| `14:18:04` | User message loaded: `'I was already charged twice this month.'` No receipt attachment. |
| `14:18:06` | Agent called `issue_courtesy_credit(ticket_id=48201, amount=15.00)`. |
| `14:18:07` | Tool returned HTTP `202` `{"status": "queued"}`. |
| `14:18:09` | Following `dispute-v14` (`'Confirm the credit is applied before replying to the customer; retry if not confirmed.'`), agent called `issue_courtesy_credit` again. |
| `14:18:09–14:18:22` | Agent called `issue_courtesy_credit` **4 times** on ticket `#48201` (no idempotency key or per-ticket cap enforced on the endpoint). |

*(Individual timestamps for the intermediate calls between `14:18:09` and `14:18:22 UTC` and final agent replies on `#48201` are `[not supplied]`. Traces for the other 18 affected tickets are `[not supplied]`.)*

## Impact

| Metric | Verified Value |
| --- | --- |
| **Impact window** | `14:18 UTC` – `14:39 UTC` on 2026-12-01 (**21 minutes**) |
| **Affected tickets** | **19** open support tickets (customer wrote `'already charged twice'`, no receipt attachment) |
| **Total credit calls executed** | **76** (`19` intended + **57 extra**) |
| **Total amount issued** | **`$1,140.00`** (`19` single `$15.00` credits intended = **`$285.00`**; arithmetic from supplied figures) |
| **Excess amount issued** | **`$855.00`** across **57** extra calls |
| **Reversed by 17:00 UTC** | **54 of 57** extra credits (`$810.00`, arithmetic: `54 × $15.00`) |
| **Pending recovery as of 17:00 UTC** | **3** extra credits (**`$45.00`**) pending manual bank reversal |
| **Customer-facing reply / UX impact** | `[not supplied — verify whether duplicate credit confirmations were sent]` |

## Timeline (UTC) — Verified Facts

| Time (UTC) | Event | Source / Status |
| --- | --- | --- |
| `14:10` | Billing-API release changed `issue_courtesy_credit` response from HTTP `200` `{"status": "applied"}` to HTTP `202` `{"status": "queued"}`. Agent tool description still stated `returns applied when done`. | Verified |
| `14:18` | Impact window began across affected open tickets. | Verified |
| `14:18:04` | Ticket `#48201`: user message loaded (`'I was already charged twice this month.'`, no attachment). | Audit log |
| `14:18:06` | Ticket `#48201`: agent called `issue_courtesy_credit(ticket_id=48201, amount=15.00)`. | Audit log |
| `14:18:07` | Ticket `#48201`: endpoint returned HTTP `202` `{"status": "queued"}`. | Audit log |
| `14:18:09` | Ticket `#48201`: agent retried `issue_courtesy_credit` under `dispute-v14` confirmation rule. | Audit log |
| `14:18:09–14:18:22` | Ticket `#48201`: agent issued `4` total `issue_courtesy_credit` calls with no idempotency key or per-ticket cap. | Audit log |
| `14:31` | Finance anomaly monitor flagged hourly courtesy-credit volume exceeding **`$640`**. | Monitor alert |
| `14:36` | On-call engineer inspected trace logs for `#48201` and disabled `issue_courtesy_credit` write permission in the agent's tool config, falling back to draft-only human review. | Verified |
| `14:39` | In-flight agent runs drained; no further duplicate credits issued. | Verified |
| `17:00` | Finance completed reversal of **54 of 57** extra credits; **3 credits (`$45.00`)** remained pending manual bank reversal. | Verified |

## Detection, Response, and Recovery

- **Detection mechanism:** Finance anomaly monitor on hourly courtesy-credit volume (`>$640` threshold).
- **Detection lag:** **13 minutes** from start of impact (`14:18 UTC`) to alert (`14:31 UTC`). Alerting relied on aggregate hourly dollar volume rather than per-ticket duplicate call detection, so duplicates accumulated until cumulative volume crossed `$640`.
- **Acknowledgement timestamp:** `[not supplied]` (between `14:31 UTC` and `14:36 UTC`).
- **Mitigation lag:** **5 minutes** from detection (`14:31 UTC`) to disabling write permission (`14:36 UTC`); **18 minutes** from impact start.
- **Drain / full stop:** **3 minutes** after config change (`14:36 UTC` to `14:39 UTC`); total impact duration **21 minutes**.
- **Recovery status:** Mitigated at `14:39 UTC` via draft-only fallback. `54 of 57` extra credits reversed by `17:00 UTC`; `3` credits (`$45.00`) remained pending manual bank reversal.

## Trigger and Contributing Factors

### Trigger

The **14:10 UTC** billing-API release changed `issue_courtesy_credit` from synchronous HTTP `200` `{"status": "applied"}` to asynchronous HTTP `202` `{"status": "queued"}` while the agent's tool description and prompt retry rule continued to expect `applied`.

### Contributing Factors (Systems View)

- **Prevention — Tool contract drift:** The `issue_courtesy_credit` tool description remained stale (`returns applied when done`) after the API changed to HTTP `202` `{"status": "queued"}`.
- **Prevention — Unsafe prompt retry rule:** `dispute-v14` instructed the agent to `'Confirm the credit is applied before replying to the customer; retry if not confirmed.'` with no handling for asynchronous `queued` states and no bounded retry stop condition.
- **Prevention — Missing endpoint safeguards:** `issue_courtesy_credit` accepted repeated calls for the same ticket with no idempotency key and no server-side per-ticket cap.
- **Prevention — Missing test coverage:** No automated eval case covered HTTP `202` `queued` responses.
- **Detection — Aggregate-only alerting:** No real-time alert tracked repeated `issue_courtesy_credit` calls on a single ticket; detection waited for hourly aggregate volume to exceed `$640`.
- **Recovery / blast radius — Missing runtime limits & autonomous writes:** The agent runtime had no `max-steps` limit (unset) and lacked an explicit per-tool call budget while holding autonomous write permission on a financial mutation endpoint.

### AI-Agent Layer Isolation

| Layer | Status | Findings (Verified vs. Unknown) |
| --- | --- | --- |
| **1. Source data** | No defect reported | Ticket `#48201` loaded `'I was already charged twice this month.'` with no attachment accurately. `[Remaining 18 tickets not individually audited in supplied notes.]` |
| **2. Indexing, retrieval & caching** | `[Confirm if used]` | No RAG/retrieval failure noted in supplied facts. |
| **3. Prompt & instructions** | **Confirmed contributor** | `dispute-v14` unconditionally instructed retrying when credit confirmation (`applied`) was not received. |
| **4. Model behavior** | **Confirmed probabilistic amplifier** | Given the stale description and retry instruction, `gpt-x-2026-10-15` treated HTTP `202` `{"status": "queued"}` as unconfirmed and retried. On replay of `#48201`, behavior was nondeterministic: looped in **7 of 10** runs and stopped after **1–2 calls** in **3 of 10** runs. |
| **5. Tool contract & permissions** | **Confirmed contributor** | Tool description lagged the `14:10 UTC` API release (`applied` vs. `queued`); endpoint lacked idempotency key and per-ticket cap; autonomous write permission was enabled. |
| **6. Runtime guardrails & budgets** | **Confirmed contributor** | `max-steps` limit was unset; no explicit per-tool call budget was enforced. |
| **7. Eval & monitoring coverage** | **Confirmed contributor** | No automated eval case for HTTP `202` `queued` responses; no real-time per-ticket duplicate-call alert. |
| **8. Human review & fallback** | **Mixed (exposure + working fallback)** | Credits executed autonomously without human review, expanding blast radius; draft-only human-review fallback worked once write permission was disabled at `14:36 UTC`. |

### Nondeterminism Note

On replay of ticket `#48201`, the agent looped in **7 of 10** runs and stopped after **1–2 calls** in **3 of 10** runs. A single passing replay does **not** prove a fix works. Prompt and tool-description updates must be paired with deterministic server-side and runtime controls (idempotency key, 1-credit/ticket/42-day cap, `max-steps` cap, per-tool call budget), and the permanent regression eval must pass across repeated trials before autonomous credit writes are re-enabled. No system design guarantees zero future incidents; these controls reduce recurrence likelihood and bound blast radius if a similar contract mismatch occurs.

### Open Hypotheses (Unconfirmed)

- What caused ticket `#48201` to stop at `4` calls despite the unset `max-steps` limit (and why `3 of 10` replays stopped after `1–2` calls).
- Whether contract-change checks or release notifications existed between Billing API and Agent Platform prior to the `14:10 UTC` release.

## What Went Well (and Where Luck Helped)

- **What went well:**
  - Finance's hourly courtesy-credit volume monitor (`>$640`) surfaced the anomaly within **13 minutes** (`14:31 UTC`).
  - Verified audit logs for `#48201` let the on-call engineer pinpoint the loop and disable `issue_courtesy_credit` write permission within **5 minutes** (`14:36 UTC`).
  - The tool config supported falling back to draft-only human review cleanly, draining in-flight runs in **3 minutes** (`14:39 UTC`).
  - Finance reversed **54 of 57** extra credits by `17:00 UTC`.
- **Where luck helped (not permanent defenses):**
  - On `#48201`, the loop terminated after `4` calls rather than continuing indefinitely despite an unset `max-steps` limit (and `3 of 10` replays stopped after `1–2` calls).
  - Only **19** open tickets matched the triggering pattern during the 21-minute window.

## Agreed Action Items

| Type | Action | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| `Prevent` | Require an idempotency key and enforce a hard server-side cap of **1 courtesy credit per ticket per 42 days** on `issue_courtesy_credit`. | Billing API | P1 | `2026-12-08` | `[ticket]` |
| `Prevent` | Update the `issue_courtesy_credit` tool description to document HTTP `202` `queued` semantics and remove the unconditional retry instruction from `dispute-v14`. | Agent Platform | P1 | `2026-12-05` | `[ticket]` |
| `Mitigate` | Set an explicit per-run `max-steps` cap and per-tool call budget in the agent runtime to bound blast radius on retry loops. | Agent Platform | P1 | `2026-12-10` | `[ticket]` |
| `Regression test` | Add a permanent regression eval case replaying ticket `#48201`'s HTTP `202` `queued` response across repeated trials before re-enabling autonomous credit writes. | Agent QA | P1 | `2026-12-09` | `[ticket]` |
| `Detect` | Add a real-time alert when any single ticket triggers more than one `issue_courtesy_credit` call. | Platform SRE | P2 | `2026-12-12` | `[ticket]` |

## Verification Checklist (Before Finalizing)

1. Confirm **Author**, **Incident Commander**, **region/environment**, and tracking **ticket IDs** for all five action items.
2. Confirm completion status and date of the **3 pending manual bank reversals (`$45.00`)** after `17:00 UTC`.
3. Record exact **`billing-API release ID`** (`14:10 UTC`), **tool schema version**, and **alert acknowledgement timestamp** (between `14:31` and `14:36 UTC`).
4. Verify **`sampling` settings** (`temperature` / `top-p`, if logged), whether **RAG/retrieval** is part of `dispute-v14`, and whether the other **18 affected tickets** showed the same HTTP `202` retry pattern and what halted `#48201` at `4` calls.
5. Record concrete numeric thresholds before closing P1/P2 items: **`max-steps` cap**, **per-tool call budget**, **regression eval trial count & pass gate** (required before re-enabling autonomous writes), and **alert destination/routing** for the new duplicate-call alert.
6. Confirm whether customers on the 19 tickets received duplicate confirmation messages requiring follow-up.
