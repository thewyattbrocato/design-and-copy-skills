# Draft Incident Postmortem — LichenSearch Help-Center Assistant Wrong Return-Window Answers

| Field | Value |
| --- | --- |
| **Incident ID** | `[incident ID]` |
| **Date** | `[incident date UTC]` (notes reference Monday–Thursday; exact calendar dates and time zone unverified) |
| **Severity** | `[severity]` |
| **Status** | `Draft` (pending log verification) |
| **Service / Region** | LichenSearch help-center assistant / `[region]` |
| **Author** | `[author]` |
| **Incident Commander** | `[incident commander]` |
| **Scope tier** | Full postmortem (production customer-facing policy errors; potential policy-exception exposure) |

## Summary

Following Monday's launch of an updated 30-day return policy, the LichenSearch help-center assistant gave shoppers incorrect 60-day return-window answers. Support flagged 4 customer tickets mentioning the 60-day answer, all received between Tuesday and Thursday `[dates/UTC times unverified]`. The updated 30-day policy document is confirmed live on the public help site, but retrieval logs, vector re-indexing status, prompt version, total affected conversations, current recovery status, and policy-exception impact are not yet verified.

## AI Configuration and Trace Snapshot

| Setting | Value |
| --- | --- |
| **Model and snapshot ID** | `[model snapshot]` |
| **Prompt / instruction version** | `[prompt version]` |
| **Tool schema & API versions** | `[tool schema / API version — confirm whether the assistant calls any tools]` |
| **Retrieval / index version** | `[index version]` (also record `[embedding model version]`, `[cache version]`) |
| **Runtime guardrails** | `[runtime guardrails — freshness gates, policy-value checks, citation rules, max-steps/budgets; confirm if unset]` |
| **Sampling / determinism settings** | `[sampling / determinism settings — not supplied in notes]` |
| **Representative failing trace** | `[representative trace UTC — user query, retrieved chunk IDs/scores, cache status, prompt/context snapshot, final output; redact PII before sharing outside the incident channel]` |

## Impact

- **Confirmed:** Support flagged 4 customer tickets mentioning the assistant's 60-day return-window answer, received between Tuesday and Thursday `[dates, time zone unverified]`.
- **Unverified / pending:**
  - Total affected conversations: `[affected conversation count]`
  - Unique affected shoppers: `[affected shopper count]`
  - Impact window and duration: `[start UTC]` to `[end UTC]` (`[duration]`)
  - Recovery status: `[confirm whether 60-day answers are still occurring]`
  - Policy exceptions / financial exposure: `[policy exceptions issued / dollar exposure — unknown]`

## Timeline (UTC)

All days below come from early notes without calendar dates, clock times, or time zones. Treat them as unverified until matched to UTC logs.

| Timestamp (UTC) | Event | Verification |
| --- | --- | --- |
| `Monday [date, HH:MM UTC; zone unverified]` | Updated 30-day return policy launched (currently confirmed live on the public help site) | Reported in notes; verify CMS publish and public-site live timestamps |
| `Tuesday–Thursday [dates, HH:MM UTC; zone unverified]` | Support received 4 customer tickets mentioning the 60-day return-window answer | Reported in notes; verify per-ticket UTC timestamps and check for earlier/later tickets |
| `[detection UTC]` | First automated alert or escalation to the AI team | `[unverified]` |
| `[mitigation UTC]` | Containment or fix applied (if any) | `[unverified]` |
| `[recovery UTC]` | First verified time the assistant stopped returning 60-day answers | `[unverified]` |

> **Unconfirmed event kept out of verified timeline:** Someone suspects the embedding pipeline stalled on Monday night (`[date, HH:MM UTC; zone unverified]`). Do not treat this as a timeline fact until job logs confirm or rule it out.

## Detection, Response, and Recovery

- **Detection path:** Known detection came via Support flagging 4 customer tickets. `[Verify whether any automated monitoring, freshness alert, or scheduled eval fired earlier or failed to detect the mismatch.]`
- **Time to detect:** `[detection lag — pending launch UTC and first alert/ticket UTC]`
- **Time to mitigate:** `[mitigation lag — pending detection UTC and containment/recovery UTC]`
- **Current state:** `[confirm active mitigation or fallback status]`
- **What went well:** Support surfaced the policy discrepancy via flagged tickets. `[Complete remaining items after review — separate deliberate defenses from lucky breaks.]`

## Trigger and Causal Analysis

- **Trigger (confirmed event, unverified as sole trigger):** Monday's policy update changing the return window from 60 days to 30 days.
- **Systems framing:** No individual fault is assumed or assigned. Investigation should identify which automated system controls (policy-to-index propagation, cache invalidation, prompt single-source-of-truth, staleness detection, or output validation) allowed outdated policy information to reach shoppers.

### Known Facts vs. Open Hypotheses

| Status | Item |
| --- | --- |
| **Known** | Updated 30-day return policy doc is live on the public help site. |
| **Known** | 4 Support tickets received between Tuesday and Thursday mentioned a 60-day return-window answer from the assistant. |
| **Not yet checked** | Retrieval logs (which document chunks were returned and with what scores). |
| **Not yet checked** | Whether the vector re-index job ran or completed after Monday's policy edit. |
| **Hypothesis (unconfirmed)** | The embedding pipeline stalled on Monday night, leaving the updated 30-day policy unindexed. |
| **Hypothesis (unconfirmed)** | An older 60-day document chunk remained cached or indexed with a higher similarity score than the updated 30-day chunk. |
| **Hypothesis (unconfirmed)** | The system prompt still mentions or hard-codes the 60-day return window. |

### AI-Agent Layer Isolation

| Layer | Status | What Is Known / Open Question |
| --- | --- | --- |
| **1. Source data** | Partially verified | Public help site shows the updated 30-day policy doc. Verify no secondary help article, FAQ, regional page, or internal record still states 60 days. |
| **2. Indexing, retrieval & caching** | Unverified | Retrieval logs and re-index job history not yet checked. Holds two open hypotheses: Monday-night embedding pipeline stall, and stale cached/higher-scoring 60-day chunk. |
| **3. Prompt & instructions** | Unverified | `[prompt version]` unknown. Holds one open hypothesis: system prompt still mentions 60 days (or conflicts with retrieved context). |
| **4. Model behavior** | Unverified | `[model snapshot]` and trace unknown. Confirm whether the model ignored valid 30-day context or relied on stale pretraining/memory once retrieval and prompt are checked. |
| **5. Tool contract & permissions** | Unverified | Confirm whether the assistant calls any policy-lookup, order, or refund tools and whether any tool description or API response still encodes 60 days. |
| **6. Runtime guardrails & budgets** | Unverified | Confirm whether any deterministic policy-value check, document-freshness gate, or citation enforcement exists (or is unset). |
| **7. Eval & monitoring coverage** | Unverified | Confirm whether post-publish index-freshness checks, policy-change regression evals, or answer-drift alerts exist. |
| **8. Human review & fallback** | Unverified | Confirm whether shoppers were issued policy exceptions based on assistant output, and whether responders can toggle a fallback/cite-only mode or pause policy answers quickly. |

### Nondeterminism Check

- **Observed replay rate:** `[X of Y identical trials — not yet run]`
- Once a failing trace is captured, run repeated identical replays before attributing the failure to retrieval, prompt, or model nondeterminism. A single passing replay does not prove a fix; pair any prompt or retrieval fix with deterministic controls (index/cache checks and policy verification) and a multi-trial regression eval.

## Action Items (Draft — Adjust Conditional Items After RCA)

| Type | Action | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| `Mitigate` | Verify whether 60-day answers are still being served; if active, apply immediate containment (re-index/cache purge, prompt fix, or cite-only fallback) and record recovery UTC. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Mitigate` | Complete Support audit of all return-window conversations since Monday's launch and document policy-exception decisions for any affected shoppers. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Prevent` | *(Conditional on confirmed failing layer)* Add the smallest deterministic gate that prevents stale policy answers on update — e.g., automated re-index completion check + cache invalidation tied to policy publish, or single-source-of-truth lint blocking hard-coded return-window values in system prompts. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Detect` | Add an automated post-publish freshness probe that queries the assistant for the active return window after any policy doc update and alerts `[alert destination]` if the answer disagrees or index lag exceeds `[threshold]` within `[window]`. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Regression test` | Freeze the sanitized failing query, retrieved context, and expected 30-day policy answer into a permanent automated eval case once the failing trace is confirmed; require passing results across `[N]` repeated trials (plus deterministic index/prompt checks) before closing. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |

## Verification Checklist Before Closing the Review

1. **Containment & current live status:** Confirm whether the assistant is still returning 60-day answers right now; if so, mitigate first and record the recovery UTC timestamp.
2. **Exact affected scope & exceptions:** Query all conversations since Monday's policy launch for 60-day return-window answers to populate `[affected conversation count]`, `[affected shopper count]`, and whether any shoppers were issued policy exceptions (`[policy exceptions count / financial exposure]`). Decide whether a separate, redacted external summary/RFO or shopper outreach is needed.
3. **UTC timeline reconciliation:** Record exact UTC timestamps (and confirm the time zone of the original notes) for the Monday policy edit/launch, the Monday-night pipeline run, all 4 flagged tickets plus any additional matching tickets, first AI-team awareness, and any containment/recovery step.
4. **Retrieval logs & vector pipeline verification:** Inspect retrieval logs for the 4 flagged conversations (chunk IDs, document versions/timestamps, similarity scores, cache hit/miss). Verify whether the vector re-index and embedding pipeline jobs ran, completed, lagged, or stalled after Monday's edit, and record `[index version]` and `[embedding model version]`.
5. **Prompt, model, secondary sources & guardrails:** Pull the active `[prompt version]` (checking for any "60 days" reference), `[model snapshot]`, `[sampling / determinism settings]`, `[tool schema / API version]`, and any runtime guardrails. Confirm no secondary help doc, FAQ, or snippet still states 60 days.
6. **Multi-trial replay:** After isolating the failing trace, replay it across multiple identical trials and record `[X of Y replay rate]` to separate deterministic stale-context/prompt failures from probabilistic model behavior.
7. **Closeout fields & action-item ownership:** Replace every remaining `[placeholder]` (`[incident ID]`, `[severity]`, `[author]`, `[incident commander]`, `[region]`, and each action item's `[owner]`, `[priority]`, `[due date]`, and `[ticket]`), remove unconfirmed hypotheses once ruled out or promoted to confirmed causes, and move status from `Draft` to `In review`.
