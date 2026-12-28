# Incident Postmortem: INC-2026-0903 — Duplicate Courtesy Credits Issued by Automated Billing-Dispute Agent

| Field | Value |
| --- | --- |
| **Incident ID** | INC-2026-0903 |
| **Date** | 2026-12-01 |
| **Severity** | SEV-2 |
| **Status** | Resolved |
| **Service / System** | CairnDesk automated billing-dispute agent (`issue_courtesy_credit`) |
| **Environment / Region** | `[environment / region]` |
| **Author** | `[author]` |
| **Incident Commander** | `[incident commander]` |
| **Record Tier** | Full postmortem (production SEV-2, financial impact, autonomous agent write loop) |

## Summary

Between **14:18 UTC and 14:39 UTC (21 minutes)** on 2026-12-01, the CairnDesk automated billing-dispute agent issued duplicate `$15.00` courtesy credits on **19** open support tickets where a customer wrote `'already charged twice'` without a receipt attachment. Following a **14:10 UTC** billing-API release that changed `issue_courtesy_credit` from HTTP 200 `{"status": "applied"}` to HTTP 202 `{"status": "queued"}`, a stale tool description, an unconditional retry instruction in system prompt `dispute-v14`, an unset `max-steps` limit, and missing idempotency/cap controls allowed the agent to make **76** credit calls (`$1,140.00`) instead of the intended **19** single credits (`$285.00`), an excess of **57** calls (**`$855.00`**). Mitigation completed when an on-call engineer disabled the agent's `issue_courtesy_credit` write permission (falling back to draft-only human review) and in-flight runs drained at **14:39 UTC**. As of **17:00 UTC**, Finance had reversed **54** of the **57** extra credits (`$810.00`), with **3** credits (**`$45.00`**) pending manual bank reversal.

## Agent Configuration Snapshot

| Setting | Verified Value |
| --- | --- |
| **Model snapshot** | `gpt-x-2026-10-15` |
| **System prompt version** | `dispute-v14` (relevant line: `"Confirm the credit is applied before replying to the customer; retry if not confirmed."`) |
| **Tool contract / description** | `issue_courtesy_credit` description stated `returns applied when done` (`[tool schema version / commit]`) |
| **Downstream API release** | 14:10 UTC billing-API release changed response from HTTP 200 `{"status": "applied"}` to HTTP 202 `{"status": "queued"}` (`[billing-API release ID]`) |
| **Retrieval / index version** | `[retrieval / index version, or N/A if no RAG]` |
| **Runtime guardrails** | `max-steps` limit: **unset**; per-tool call budget: `[unset / value not recorded]`; idempotency key: **none**; per-ticket cap: **none** |
| **Sampling / determinism** | `[temperature / top-p / seed — not supplied in logs]` |
| **Fallback mode** | Draft-only human review when `issue_courtesy_credit` write permission is disabled |

## Impact

| Metric | Verified Figure |
| --- | --- |
| **Impact window** | 2026-12-01, 14:18 UTC–14:39 UTC (**21 minutes**) |
| **Affected tickets** | **19** open support tickets matching `'already charged twice'` with no receipt attachment |
| **Total credit calls issued** | **76** (`$1,140.00` at `$15.00` each) |
| **Intended credit calls** | **19** (`$285.00` at `$15.00` each, derived from 19 × `$15.00`) |
| **Excess / duplicate calls** | **57** (`$855.00` excess) |
| **Reversed as of 17:00 UTC** | **54** of 57 extra credits (`$810.00`, derived from 54 × `$15.00`) |
| **Remaining pending reversal** | **3** credits (**`$45.00`**), pending manual bank reversal (`[final completion UTC]`) |

*Note: Exact per-ticket call counts are only supplied for representative ticket `#48201` (4 calls); total volume across the 19 affected tickets was 76 calls.*

## Timeline (UTC)

All timestamps below are verified from supplied logs and alerts unless marked otherwise.

| Time (UTC) | Event | Source / Status |
| --- | --- | --- |
| **14:10** | Billing-API release changed `issue_courtesy_credit` response from HTTP 200 `{"status": "applied"}` to HTTP 202 `{"status": "queued"}`. The agent's tool description continued to say `returns applied when done`. | Verified |
| **14:18** | Impact window started across open support tickets where a customer wrote `'already charged twice'` with no receipt attachment. | Verified |
| **14:18:04** | Ticket `#48201`: User message loaded (`"I was already charged twice this month."`, no attachment). | Verified (audit log) |
| **14:18:06** | Ticket `#48201`: Agent called `issue_courtesy_credit(ticket_id=48201, amount=15.00)`. | Verified (audit log) |
| **14:18:07** | Ticket `#48201`: Tool returned HTTP 202 `{"status": "queued"}`. | Verified (audit log) |
| **14:18:09** | Ticket `#48201`: Following `dispute-v14`'s instruction (`"Confirm the credit is applied before replying to the customer; retry if not confirmed."`), agent called `issue_courtesy_credit` again. | Verified (audit log) |
| **14:18:09–14:18:22** | Ticket `#48201`: Agent called `issue_courtesy_credit` **4 times total** (individual timestamps for calls 3–4 not supplied). Endpoint had no idempotency key and no per-ticket cap. | Verified (audit log) |
| **14:31** | Finance anomaly monitor flagged hourly courtesy-credit volume exceeding **`$640`**. | Verified |
| **`[ack UTC]`** | On-call acknowledgement timestamp. | `[unverified]` |
| **14:36** | On-call engineer inspected trace logs for `#48201` and disabled the `issue_courtesy_credit` write permission in the agent's tool config, falling back to draft-only human review. | Verified |
| **14:39** | In-flight runs drained; no further duplicate credits issued. Impact window ended. | Verified |
| **17:00** | Finance had reversed **54** of the **57** extra credits; **3** credits (`$45.00`) remained pending manual bank reversal. | Verified |

## Detection, Response, and Recovery

- **How detected:** Finance anomaly monitor flagged hourly courtesy-credit volume exceeding `$640` at **14:31 UTC**.
- **Detection lag:** **13 minutes** from start of impact (`14:18 UTC` → `14:31 UTC`), and **21 minutes** after the `14:10 UTC` billing-API release.
- **Response / mitigation lag:** **5 minutes** from alert (`14:31 UTC`) to disabling write permission (`14:36 UTC`); **8 minutes** from alert to full drain (`14:39 UTC`).
- **What slowed detection:** No real-time per-ticket alert existed for duplicate `issue_courtesy_credit` calls; detection depended on an aggregate hourly dollar threshold (`>$640`).
- **Recovery status:** Autonomous credit writes were disabled via tool-permission fallback to draft-only human review. Finance reversed 54 of 57 extra credits by 17:00 UTC; 3 credits (`$45.00`) remained pending manual bank reversal. Re-enablement status for autonomous writes is `[current status — confirm pending eval gate]`.

## Trigger and Contributing Factors

### Trigger

The **14:10 UTC** billing-API release changed `issue_courtesy_credit`'s response from synchronous HTTP 200 `{"status": "applied"}` to asynchronous HTTP 202 `{"status": "queued"}` while the agent remained configured with a stale tool description and an unconditional retry instruction.

### Failing Layers (AI-Agent Analysis)

| Layer | Status | Verified System Gap / Finding |
| --- | --- | --- |
| **1. Source data** | Not implicated | Ticket `#48201` accurately reflected the user text and missing attachment; no corrupted source record is reported. |
| **2. Indexing, retrieval & caching** | `[unverified]` | No retrieval or index details were supplied; confirm whether RAG/caching participates in this flow. |
| **3. Prompt & instructions** | **Confirmed contributing** | `dispute-v14` instructed the agent to `"Confirm the credit is applied before replying to the customer; retry if not confirmed."` It did not distinguish non-terminal asynchronous acceptance (`queued`) from failure. |
| **4. Model behavior** | **Confirmed amplifier** | Given the conflicting tool description, prompt rule, and HTTP 202 `queued` response, `gpt-x-2026-10-15` retried repeatedly in **7 of 10** replay runs on `#48201` and stopped after 1–2 calls in **3 of 10** runs. This reflects probabilistic behavior under contradictory instructions, not a standalone root cause. |
| **5. Tool contract & permissions** | **Confirmed trigger & primary contributing** | (a) Tool description drifted from the 14:10 UTC API change (still claimed `returns applied when done`). (b) Endpoint lacked an idempotency key and any per-ticket credit cap. (c) Agent held autonomous write permission for a financial action. |
| **6. Runtime guardrails & budgets** | **Confirmed contributing** | `max-steps` limit was **unset**, leaving no deterministic runtime loop stop (`[confirm per-tool call budget / timeout status]`). |
| **7. Eval & monitoring coverage** | **Confirmed contributing** | No automated eval case covered HTTP 202 `queued` responses. Monitoring only alerted on aggregate hourly volume (`>$640`), not repeated calls on a single ticket. |
| **8. Human review & fallback** | **Mitigated; lacked pre-action gate** | Credits executed autonomously without pre-action review prior to mitigation. Once triggered, disabling write permissions cleanly shifted the agent to draft-only human review. |

### Systemic Lens Summary

- **Prevention:** API response semantics changed without syncing the agent tool contract, `dispute-v14` encoded an unconditional retry rule, no automated eval tested HTTP 202 `queued`, and `issue_courtesy_credit` lacked server-side idempotency and per-ticket caps.
- **Detection:** Alerting measured aggregate hourly credit volume (`>$640`) rather than duplicate credit calls per ticket.
- **Blast radius:** An unset `max-steps` limit and absent per-ticket cap allowed repeated writes on each affected ticket until the aggregate monitor fired and write permission was disabled.

### Open Hypotheses (Unconfirmed)

- Whether the remaining **3** pending bank reversals (`$45.00`) have cleared since the 17:00 UTC checkpoint.
- Whether the 14:10 UTC billing-API release introduced HTTP 202 `queued` responses on any other tool-backed endpoints.
- Whether any affected customers received duplicate or premature replies alongside duplicate credit calls.

## Nondeterminism and Testing Notes

- On replay of ticket `#48201`, the agent looped in **7 of 10 runs (70%)** and stopped after 1–2 calls in **3 of 10 runs (30%)**.
- **Testing implication:** A single passing replay does not validate a fix. Because model retries are probabilistic, prompt wording edits alone are not sufficient to protect financial write actions.
- **Containment principle:** Hard deterministic controls — idempotency keys, a server-side 1-credit-per-ticket-per-42-days cap, an explicit runtime `max-steps` limit, and a per-tool call budget — are the primary safeguards against duplicate credits even if future prompt or API drift occurs.
- **Re-enablement gate:** Autonomous credit writes must remain gated until the permanent regression eval for `#48201` (HTTP 202 `queued`) runs across repeated trials (`[required trial count / pass criteria]`) alongside the deterministic guards. This postmortem does not assert that duplicate-credit failures can never recur.

## What Went Well (and Where Context Helped)

- **Working fallback path:** Disabling the `issue_courtesy_credit` write permission in tool config immediately routed the agent to draft-only human review without taking down support ticket handling.
- **Traceable audit logs:** Representative ticket `#48201` had timestamped audit entries for the user message, tool arguments, HTTP 202 response, and repeated calls, letting the on-call engineer isolate the mechanism within 5 minutes of the alert.
- **Existing Finance safety net:** The hourly `$640` anomaly monitor caught the spike at 14:31 UTC and bounded the impact window to 21 minutes.
- **Fast financial reversal:** Finance reversed 54 of the 57 extra credits (`$810.00`) by 17:00 UTC (within 2 hours 21 minutes of the impact ending).
- **Bounded coincidence (not a durable defense):** Only 19 matching tickets were open during the 21-minute window, keeping total excess spend to `$855.00`.

## Action Items

| Type | Action (Binary Deliverable) | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| `Prevent` | Update the agent tool description to document HTTP 202 `queued` semantics and remove the unconditional retry instruction from `dispute-v14`. | Agent Platform | P1 | 2026-12-05 | `[ticket]` |
| `Prevent` | Require an idempotency key and enforce a hard server-side cap of 1 courtesy credit per ticket per 42 days on `issue_courtesy_credit`. | Billing API | P1 | 2026-12-08 | `[ticket]` |
| `Regression test` | Add a permanent regression eval case replaying ticket `#48201`'s HTTP 202 `queued` response across repeated trials before re-enabling autonomous credit writes. | Agent QA | P1 | 2026-12-09 | `[ticket]` |
| `Mitigate` | Set an explicit per-run `max-steps` cap and per-tool call budget in the agent runtime. | Agent Platform | P1 | 2026-12-10 | `[ticket]` |
| `Detect` | Add a real-time alert firing whenever any single ticket triggers more than one `issue_courtesy_credit` call (`[alert destination / paging policy]`). | Platform SRE | P2 | 2026-12-12 | `[ticket]` |

## Verification Checklist Before Finalizing

1. **Metadata & ownership:** Confirm `[author]`, `[incident commander]`, `[environment / region]`, `[billing-API release ID]`, `[tool schema version / commit]`, and `[ticket]` IDs for all five action items.
2. **Reconciliation closeout:** Confirm whether the remaining **3** pending credits (**`$45.00`**) have completed manual bank reversal and record `[final completion UTC]`.
3. **Timeline gaps:** Confirm `[ack UTC]` and, if needed for audit records, exact timestamps for calls 3–4 on ticket `#48201` (currently grouped in `14:18:09–14:18:22 UTC`).
4. **Agent configuration details:** Record `[temperature / top-p / seed]`, `[retrieval / index version, or N/A]`, and whether any per-tool timeout or call budget existed at the time of the incident.
5. **Eval & alert thresholds:** Record `[required trial count / pass criteria]` for the Agent QA regression eval gate and `[alert destination / paging policy]` for the Platform SRE duplicate-call alert.
6. **Customer & endpoint scope:** Confirm whether the 19 affected tickets received duplicate customer replies and whether any other billing-API endpoints switched to HTTP 202 `queued` in the 14:10 UTC release.
