# Postmortem: INC-2026-0903 — Duplicate Courtesy Credits in CairnDesk Billing-Dispute Agent

| Field | Value |
| --- | --- |
| **Incident ID** | INC-2026-0903 |
| **Date** | 2026-12-01 |
| **Severity** | SEV-2 |
| **Status** | Resolved *(3 manual bank reversals pending as of 2026-12-01 17:00 UTC)* |
| **Service / Region** | CairnDesk automated billing-dispute agent (`[region]`) |
| **Incident Commander** | `[incident commander]` |
| **Author** | `[author]` |
| **Review Tier** | Full internal postmortem *(production financial impact)* |

## Summary

Between **2026-12-01 14:18 UTC and 14:39 UTC (21 minutes)**, the CairnDesk automated billing-dispute agent issued duplicate `$15.00` courtesy credits on **19 open support tickets** where customers wrote `"already charged twice"` without a receipt attachment. A Billing API release at **14:10 UTC** changed `issue_courtesy_credit` responses from HTTP 200 `{"status": "applied"}` to HTTP 202 `{"status": "queued"}`, while the agent's tool description still documented `returns applied when done`, system prompt `dispute-v14` instructed unconditional retries until `"applied"` was confirmed, the runtime had `max-steps` unset, and the endpoint lacked an idempotency key or per-ticket cap. Across those 19 tickets, the agent executed **76 credit calls totaling $1,140.00** instead of the intended **19 single credits ($285.00)** — an excess of **57 calls ($855.00)**. On-call disabled `issue_courtesy_credit` write permissions at **14:36 UTC** (falling back to draft-only human review); in-flight runs drained by **14:39 UTC**, and Finance reversed **54 of 57 extra credits ($810.00)** by **17:00 UTC**, with **3 credits ($45.00)** pending manual bank reversal.

## Agent Configuration & Trace Snapshot

| Setting | Verified Value |
| --- | --- |
| **Model and snapshot ID** | `gpt-x-2026-10-15` |
| **Prompt / instruction version** | `dispute-v14` *(includes: `"Confirm the credit is applied before replying to the customer; retry if not confirmed."`)* |
| **Tool schema & API versions** | `issue_courtesy_credit(ticket_id, amount)` — tool description stated `returns applied when done` (`[tool schema version]`); Billing API release deployed at `14:10 UTC` (`[billing API release / commit]`) |
| **Retrieval / index version** | `[retrieval / index version — confirm whether RAG was used]` |
| **Runtime guardrails** | `max-steps`: **unset**; per-tool call budget: `[confirm current value — none enforced during incident]`; timeout / rate limit: `[timeout / rate limit]`; endpoint idempotency key: **none**; server-side per-ticket cap: **none** |
| **Permission mode** | Autonomous credit writes enabled until `14:36 UTC`; draft-only human review fallback thereafter |
| **Sampling / determinism settings** | `[temperature / top-p / seed — not supplied]` |

### Representative Trace — Ticket `#48201` *(verified in audit log)*

| Timestamp (UTC) | Event |
| --- | --- |
| `14:18:04` | User message loaded: `"I was already charged twice this month."` No receipt attachment. |
| `14:18:06` | Agent called `issue_courtesy_credit(ticket_id=48201, amount=15.00)`. |
| `14:18:07` | Tool returned HTTP 202 `{"status": "queued"}` *(changed from HTTP 200 `{"status": "applied"}` at 14:10 UTC; tool description still stated `returns applied when done`)*. |
| `14:18:09` | Under `dispute-v14` (`"Confirm the credit is applied before replying to the customer; retry if not confirmed."`), agent called `issue_courtesy_credit` again. |
| `14:18:09–14:18:22` | Agent called `issue_courtesy_credit` 4 times on ticket `#48201`; the endpoint had no idempotency key and no per-ticket cap. |

*Note: Ticket `#48201` contains internal ticket ID context; keep this trace in internal engineering channels only.*

## Impact

| Metric | Verified Value |
| --- | --- |
| **Impact window** | `2026-12-01 14:18 UTC` to `14:39 UTC` |
| **Duration** | `21 minutes` |
| **Affected tickets** | `19` open support tickets matching `"already charged twice"` with no receipt attachment (`[unique customer count, if different from 19]`) |
| **Credit calls issued** | `76` calls totaling `$1,140.00` (`$15.00` each) |
| **Intended credit calls** | `19` single credits totaling `$285.00` (`$15.00` each) |
| **Excess credits issued** | `57` extra calls totaling `$855.00` |
| **Reversal status (as of 17:00 UTC)** | `54` of `57` extra credits (`$810.00`) reversed by Finance; `3` credits (`$45.00`) pending manual bank reversal (`[final settlement status]`) |
| **Customer-facing reply impact** | `[confirm whether duplicate or delayed replies were sent on affected tickets]` |

## Timeline (2026-12-01, UTC)

All entries below are verified facts from logs, release records, or Finance status reports unless explicitly marked as placeholders.

| Time (UTC) | Category | Event |
| --- | --- | --- |
| `14:10` | Trigger | Billing API release changed `issue_courtesy_credit` response from HTTP 200 `{"status": "applied"}` to HTTP 202 `{"status": "queued"}`. Agent tool description continued to state `returns applied when done`. |
| `14:18` | Impact start | First duplicate credit loop began across the 19 affected open support tickets. |
| `14:18:04` | Evidence | Ticket `#48201`: User message `"I was already charged twice this month."` loaded with no attachment. |
| `14:18:06` | Evidence | Ticket `#48201`: First `issue_courtesy_credit(ticket_id=48201, amount=15.00)` call sent. |
| `14:18:07` | Evidence | Ticket `#48201`: Tool returned HTTP 202 `{"status": "queued"}`. |
| `14:18:09` | Evidence | Ticket `#48201`: Agent called `issue_courtesy_credit` again under `dispute-v14` retry rule. |
| `14:18:09–14:18:22` | Evidence | Ticket `#48201`: Agent called `issue_courtesy_credit` 4 times; endpoint enforced no idempotency key and no per-ticket cap. |
| `14:31` | Detection | Finance anomaly monitor flagged hourly courtesy-credit volume exceeding `$640`. |
| `[ack UTC]` | Response | `[acknowledgement timestamp not supplied]` |
| `14:36` | Mitigation | On-call engineer inspected trace logs for `#48201` and disabled `issue_courtesy_credit` write permission in agent tool config, switching to draft-only human review. |
| `14:39` | Impact end | In-flight runs drained; no further duplicate credits issued. |
| `17:00` | Cleanup | Finance had reversed `54` of `57` extra credits (`$810.00`); `3` credits (`$45.00`) remained pending manual bank reversal. |

## Detection, Response, and Recovery

- **How detected:** Automated Finance anomaly monitor alerted when hourly courtesy-credit volume exceeded `$640`.
- **Change-to-impact interval:** `8 minutes` (`14:10 UTC` → `14:18 UTC`).
- **Detection lag (time to detect):** `13 minutes` (`14:18 UTC` → `14:31 UTC`).
- **Detection-to-config-disable:** `5 minutes` (`14:31 UTC` → `14:36 UTC`).
- **Config-disable-to-drain:** `3 minutes` (`14:36 UTC` → `14:39 UTC`).
- **Mitigation lag (detection to end of impact):** `8 minutes` (`14:31 UTC` → `14:39 UTC`).
- **Partial financial recovery:** `2 hours 21 minutes` after impact ended (`14:39 UTC` → `17:00 UTC`) for 54 of 57 extra credits; 3 credits (`$45.00`) remained pending manual bank reversal.
- **What slowed detection and containment:**
  - Alerting depended on an hourly aggregate Finance volume threshold (`>$640`) rather than a real-time per-ticket duplicate-call alert, allowing 13 minutes of duplicate disbursements before firing.
  - No automated API-to-tool-schema contract check flagged the response change before production traffic hit the agent.
  - Already in-flight runs continued for 3 minutes after write permission was disabled at `14:36 UTC`.

## Trigger and Contributing Factors

- **Trigger:** The `14:10 UTC` Billing API release changed `issue_courtesy_credit` from synchronous HTTP 200 `{"status": "applied"}` to asynchronous HTTP 202 `{"status": "queued"}` while the agent's tool description still documented `returns applied when done`.
- **Contributing factors (systems view):**
  - **Prevention — Contract drift:** No automated check coupled Billing API response schema changes to the agent's tool description.
  - **Prevention — Unbounded retry instruction:** System prompt `dispute-v14` instructed the agent to confirm `"applied"` and retry otherwise, without handling asynchronous `queued` responses.
  - **Prevention — Missing endpoint guards:** `issue_courtesy_credit` accepted repeated calls for the same ticket with no idempotency key and no server-side per-ticket cap.
  - **Prevention — Missing runtime limits:** The agent runtime had `max-steps` unset and lacked a per-tool call budget to halt repeated credit calls.
  - **Prevention — Eval gap:** Automated evaluation coverage had no test case covering HTTP 202 `queued` responses.
  - **Detection — Aggregate-only monitoring:** Only an hourly `$640` volume threshold monitored courtesy credits; no alert fired on multiple credit calls per ticket.
  - **Blast radius / recovery:** Autonomous writes were enabled without deterministic call limits, turning each retry loop into live credit payouts that required Finance reversal (with 3 manual bank reversals still pending as of `17:00 UTC`).

### AI-Agent Layer Isolation

| Layer | Status | Findings (Verified vs. Unconfirmed) |
| --- | --- | --- |
| **1. Source data** | Not implicated *(unconfirmed)* | `[verify whether affected accounts actually had duplicate charges; trace trigger was the customer message plus HTTP 202 API response]` |
| **2. Indexing, retrieval & caching** | Not implicated / `[confirm]` | No RAG or cache layer cited in supplied logs. |
| **3. Prompt & instructions** | **Confirmed contributing factor** | `dispute-v14` instructed `"Confirm the credit is applied before replying to the customer; retry if not confirmed."` with no stop rule for HTTP 202 `queued`. |
| **4. Model behavior** | **Confirmed amplification (not sole root cause)** | Given the stale description, `queued` status, and retry instruction, `gpt-x-2026-10-15` looped on replay of `#48201` in 7 of 10 runs and stopped after 1–2 calls in 3 of 10 runs. |
| **5. Tool contract & permissions** | **Confirmed trigger & primary missing guard** | `14:10 UTC` release shifted HTTP 200 `applied` → HTTP 202 `queued` while tool description remained `returns applied when done`. No idempotency key, no per-ticket cap, and autonomous writes enabled. |
| **6. Runtime guardrails & budgets** | **Confirmed contributing factor** | `max-steps` was unset; no per-tool call budget halted repeated calls. |
| **7. Eval & monitoring coverage** | **Confirmed contributing factor** | No automated eval case covered HTTP 202 `queued`. No per-ticket duplicate-call alert existed; only the hourly `$640` volume monitor fired. |
| **8. Human review & fallback** | **Partial defense (mitigation worked)** | No pre-write approval gate existed for repeated credits before `14:36 UTC`, though tool config allowed switching cleanly to draft-only human review once detected. |

### Open Hypotheses (Unconfirmed)

- Why the 19 affected tickets all matched `"already charged twice"` without a receipt attachment — e.g., whether other phrasing or receipt-attached flows took a different branch or simply had no traffic during `14:18–14:39 UTC` (`[confirm routing / workflow criteria]`).
- Whether `gpt-x-2026-10-15` retries more persistently on HTTP 202 responses than prior model snapshots (no comparative baseline supplied).
- Why the 3 remaining credits (`$45.00`) required manual bank reversal after `17:00 UTC` (e.g., bank settlement state vs. processor window — `[confirm with Finance]`).
- Whether calls completed between `14:36 UTC` and `14:39 UTC` had already passed permission checks prior to the config change (`[confirm drain mechanism]`).

## Nondeterminism & Testing Discipline

- **Observed replay rate (ticket `#48201`):** Across 10 replay runs, the agent **looped in 7 of 10 runs** and **stopped after 1–2 calls in 3 of 10 runs**.
- **Single-pass caveat:** A single passing replay does **not** prove a fix works — under the broken configuration, 3 of 10 runs already stopped after 1–2 calls by chance.
- **Deterministic guards over prompt edits alone:** Updating `dispute-v14` and the tool description reduces ambiguity, but financial writes must not rely on prompt compliance alone. Server-side idempotency, the 1-credit-per-ticket-per-42-days hard cap, `max-steps`, and per-tool call budgets are required deterministic backstops.
- **Gate before restoring autonomy:** Autonomous credit writes must remain disabled until the permanent HTTP 202 `queued` regression eval passes across repeated trials (`[trial count and pass threshold]`) and the deterministic server-side guards are verified in place. Even with these controls, no postmortem can guarantee duplicate-credit failures can never recur across future API or workflow changes.

## What Went Well (and Where Luck Helped)

**What went well:**
- Finance anomaly monitoring caught the aggregate volume spike at `14:31 UTC` (13 minutes after impact began).
- Audit logs captured ticket `#48201`'s full sequence, enabling diagnosis and mitigation within 5 minutes of alert (`14:31 UTC` → `14:36 UTC`).
- Disabling `issue_courtesy_credit` write permissions cleanly shifted the agent to draft-only human review without halting support triage.
- Finance reversed 54 of 57 extra credits (`$810.00`) by `17:00 UTC`.

**Where luck helped (do not treat as permanent defenses):**
- Sampling nondeterminism caused `#48201` to stop after 1–2 calls in 3 of 10 replay runs; stopping early was probabilistic, not enforced.
- Impact volume crossed the `$640` hourly Finance threshold in 13 minutes; lower-volume traffic or isolated ticket loops could have run below that aggregate alert much longer.
- Only 19 matching tickets arrived during the 21-minute window; higher volume would have scaled duplicate payouts without hard caps.

## Action Items

| Type | Action | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| `Prevent` | Require an idempotency key and enforce a hard server-side cap of 1 courtesy credit per ticket per 42 days on `issue_courtesy_credit`. | Billing API | P1 | 2026-12-08 | `[ticket]` |
| `Prevent` | Update the agent tool description to document HTTP 202 `queued` semantics and remove the unconditional retry instruction from `dispute-v14`. | Agent Platform | P1 | 2026-12-05 | `[ticket]` |
| `Mitigate` | Set an explicit per-run `max-steps` cap and per-tool call budget in the agent runtime (`[exact cap values]`). | Agent Platform | P1 | 2026-12-10 | `[ticket]` |
| `Regression test` | Add a permanent regression eval case replaying ticket `#48201`'s HTTP 202 `queued` response across repeated trials (`[trial count and pass threshold]`) before re-enabling autonomous credit writes. | Agent QA | P1 | 2026-12-09 | `[ticket]` |
| `Detect` | Add a real-time alert when any single ticket triggers more than one `issue_courtesy_credit` call (`[alert destination]`). | Platform SRE | P2 | 2026-12-12 | `[ticket]` |

## Verification Checklist Before Finalizing

1. **Pending financial recovery:** Confirm final bank-reversal completion dates for the 3 remaining credits (`$45.00`) that were still pending as of `2026-12-01 17:00 UTC`.
2. **Action-item closure & autonomy status:** Confirm ticket IDs, exact cap values, eval trial count/pass threshold, alert destination, and current completion status (all due dates — `2026-12-05` through `2026-12-12` — precede `2026-12-26`), and verify whether autonomous credit writes remain disabled pending the regression eval gate.
3. **Customer impact & trace completeness:** Confirm whether duplicate customer-facing replies were sent on any of the 19 tickets, whether unique affected customers differ from 19, and exact call-by-call timestamps between `14:18:09` and `14:18:22 UTC` on `#48201`.
4. **Metadata & config gaps:** Fill `[author]`, `[incident commander]`, `[region]`, `[ack UTC]`, `[billing API release / commit]`, `[tool schema version]`, `[retrieval / index version]`, and `[temperature / top-p / seed]`.
