# Incident Postmortem (Draft): LichenSearch Outdated Return-Window Answers

| Field | Value |
| --- | --- |
| **Incident ID** | `[incident ID]` |
| **Incident Date** | `[YYYY-MM-DD]` (week of launch; exact calendar dates unverified) |
| **Severity** | `[severity]` |
| **Status** | Draft — pending log inspection and scope confirmation |
| **Service / Region** | LichenSearch help-center assistant (`[environment / region]`) |
| **Author** | `[author]` |
| **Incident Commander** | `[incident commander]` |
| **Audience** | Internal AI team review (do not distribute externally without redaction) |

## Summary

The LichenSearch help-center assistant told some shoppers that returns are accepted for 60 days instead of the updated 30-day return policy launched on Monday (`[YYYY-MM-DD HH:MM UTC]`, time zone unverified). Support flagged 4 customer tickets mentioning the 60-day answer, all received between Tuesday and Thursday (`[YYYY-MM-DD]` to `[YYYY-MM-DD]`, time zone unverified), while the updated 30-day policy document is live on the public help site. The root cause, total affected conversation count, mitigation status, and whether any policy exceptions were issued are currently unknown because retrieval logs, vector re-index job history, and deployed runtime/prompt configuration have not yet been inspected.

## Configuration and Trace Snapshot

| Parameter | Value |
| --- | --- |
| **Model and snapshot ID** | `[model snapshot]` |
| **Prompt / instruction version** | `[prompt version]` |
| **Tool schema & API versions** | `[tool schema / API version — confirm whether tools are used]` |
| **Retrieval / index version** | `[index version]` |
| **Embedding model & cache version/TTL** | `[embedding model]` / `[cache version and TTL]` |
| **Runtime guardrails** | `[guardrails — e.g., grounding/freshness checks, conflict checks, fallback gates, or confirm if unset]` |
| **Sampling / determinism settings** | `[sampling / determinism settings]` |
| **Observed replay rate** | `[X of Y identical trials — pending confirmed trace]` |
| **Representative trace (UTC)** | `[pending — attach one sanitized failing trace: shopper query, retrieved chunk IDs/scores/timestamps, tool calls if any, and final answer]` |

## Impact

| Dimension | Status / Value | Evidence state |
| --- | --- | --- |
| **Flagged Support tickets** | 4 customer tickets mentioning the 60-day answer | Verified |
| **Ticket receipt window** | Between Tuesday and Thursday (`[YYYY-MM-DD HH:MM UTC]` to `[YYYY-MM-DD HH:MM UTC]`, time zone unverified) | Partially verified (exact timestamps pending) |
| **Full impact window & duration** | `[start UTC]` to `[end UTC]` (`[duration]`) | Pending |
| **Total affected conversations** | `[affected count]` | Unknown |
| **Shoppers issued policy exceptions** | `[policy exceptions count / financial exposure]` | Unknown |
| **Public policy doc status** | Updated 30-day return policy doc is live on the public help site | Verified |
| **Current mitigation / recovery status** | `[confirm whether assistant is still serving 60-day answers]` | Pending |

## Timeline (UTC)

All timestamps require conversion to 24-hour UTC once logs are pulled; source notes use day names without time zones. Open hypotheses are excluded from this timeline.

| Time (UTC) | Event | Status |
| --- | --- | --- |
| Monday, `[YYYY-MM-DD HH:MM UTC]` | Updated 30-day return policy launched on the public help site (exact edit/publish timestamp pending; live status confirmed). | `[unverified timestamp]` |
| `[start UTC]` | First incorrect 60-day return-window response served by LichenSearch. | `[pending]` |
| Tuesday–Thursday, `[YYYY-MM-DD HH:MM UTC]` – `[YYYY-MM-DD HH:MM UTC]` | 4 customer tickets mentioning the 60-day answer received by Support (time zone unverified; exact per-ticket timestamps pending). | `[unverified timestamps]` |
| `[detection UTC]` | Support flagged the 4 tickets for review. | `[pending]` |
| `[mitigation UTC]` | Containment / fix applied (if any). | `[pending]` |
| `[recovery UTC]` | Confirmed return to accurate 30-day answers across repeated verification runs. | `[pending]` |

## Detection, Response, and Recovery

- **Detection method:** Manual escalation from Support based on 4 customer tickets citing the 60-day answer. No automated alert is noted as having fired (`[confirm whether policy-drift or staleness monitoring exists]`).
- **Time to detect (TTD):** `[TTD — requires policy launch UTC and first Support flag UTC]`
- **Time to mitigate (TTM):** `[TTM — requires first flag UTC and mitigation UTC]`
- **Response gaps observed so far:** Retrieval logs and vector re-index job status have not yet been inspected, leaving containment status and root cause open.

## Trigger, Contributing Factors, and AI Layer Isolation

### Apparent trigger

The return policy changed from 60 days to 30 days and launched on Monday (`[YYYY-MM-DD HH:MM UTC]`, time zone unverified). The updated 30-day document is live on the public help site, so the launch appears to be the change event that exposed outdated assistant responses. Why the assistant did not reflect the updated policy is not yet confirmed.

### Layer-by-layer status (known facts vs. open hypotheses)

Root cause must not be attributed to "the model hallucinated" or to an individual before upstream layers are checked.

| Layer | Verified facts | Open hypotheses / still to verify |
| --- | --- | --- |
| **1. Source data** | Updated 30-day return policy doc is live on the public help site. | Verify exact UTC publish time and confirm no secondary, mirror, FAQ, or PDF help-center page still lists 60 days. |
| **2. Indexing, retrieval & caching** | Retrieval logs have **not** been checked; vector re-index job execution after Monday's edit has **not** been verified. | **Hypothesis (unconfirmed):** embedding pipeline stalled on Monday night. **Hypothesis (unconfirmed):** old 60-day chunk stayed cached with a higher similarity score. Also verify upsert/deletion of superseded chunks and cache invalidation/TTL. |
| **3. Prompt & instructions** | Deployed prompt version is unknown (`[prompt version]`). | **Hypothesis (unconfirmed):** system prompt still mentions 60 days (or hardcodes return-window text). |
| **4. Model behavior** | Model snapshot is unknown (`[model snapshot]`); no trace reviewed yet. | Once retrieval and prompt inputs are captured, check whether the model misread a 30-day chunk, reconciled conflicting 30-day/60-day chunks incorrectly, or ignored grounding rules. |
| **5. Tool contract & permissions** | `[confirm whether LichenSearch invokes tools/APIs for policy lookups]` | If tools are used, verify tool schemas, descriptions, and downstream endpoints do not return or describe a 60-day window. |
| **6. Runtime guardrails & budgets** | `[confirm active guardrails]` | Check whether any freshness check, source-date preference, conflict-detection gate, or fallback-to-Support rule exists. |
| **7. Eval & monitoring coverage** | Issue surfaced via 4 Support tickets rather than automated monitoring (`[confirm alert status]`). | Verify whether post-publish re-index checks, policy-change regression evals, or drift alerts exist. |
| **8. Human review & fallback** | Policy-exception status is unknown. | Check whether shoppers were granted exceptions based on assistant output, and whether on-call can quickly disable policy answers or route them to the live help page/human support. |

### Open hypotheses (unconfirmed)

1. **Embedding pipeline stall:** The embedding pipeline stalled on Monday night (`[time zone unverified]`), leaving the vector index on pre-Monday content.
2. **Stale cached chunk outranking the update:** The previous 60-day chunk remained cached or indexed with a higher similarity score than the updated 30-day chunk.
3. **Hardcoded prompt reference:** The deployed system prompt (`[prompt version]`) still references 60 days.

### Causal lenses to complete after log review

- **Prevention:** `[pending — what gate allowed outdated policy data or prompt text to serve after Monday's launch?]`
- **Detection:** `[pending — why were 4 Support tickets the first signal instead of a post-publish check or synthetic probe?]`
- **Mitigation:** `[pending — how fast can policy answers be refreshed, cache-purged, or routed to fallback?]`
- **Recovery / blast radius:** `[pending — how many conversations and policy exceptions accrued between Monday and recovery?]`

### Nondeterminism note

Once a failing trace is captured, record the observed replay rate across multiple identical runs (`X of Y trials`). A single passing replay does **not** prove the fix works. Any prompt wording update must be paired with deterministic controls (removing hardcoded policy numbers, enforcing index/cache freshness checks, and running multi-trial regression evals) before closing the incident.

## What Went Well (and Where Luck Helped)

- **What went well:** Support flagged 4 customer tickets with the specific 60-day vs. 30-day discrepancy, providing a clear starting signal for investigation.
- **Where luck helped / to confirm:** `[pending — confirm whether early ticket escalation or any existing disclaimer limited customer impact or exception issuance.]`

## Provisional Action Items

Finalize scope, owners, priorities, due dates, and tickets once root cause is confirmed.

| Type | Action (binary done-check) | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| `Mitigate` | Verify current live answers for return-window queries; if 60-day answers still appear, purge stale cache / re-run vector index (or switch return-window responses to a live policy link / human-support fallback) and confirm consistent 30-day output across `[N]` repeated test runs. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Mitigate` | Audit all affected conversations from Monday's launch onward and send the list to Support/Ops to track customer corrections and any needed policy-exception decisions. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Prevent` | *(If indexing/caching is confirmed)* Add an automated post-publish verification gate after help-center policy edits confirming embedding/re-index job completion, removal/expiration of superseded chunks, and cache invalidation. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Prevent` | *(If prompt text is confirmed)* Remove hardcoded return-window values from `[prompt version]` / tool descriptions and source policy terms from a single canonical reference. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Detect` | Add an automated post-policy-change synthetic canary querying the updated return window and alerting `[alert channel]` within `[threshold window]` if the response diverges from the canonical policy value or cites a superseded chunk. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Regression test` | *(Mandatory once trace is confirmed)* Freeze a sanitized failing case (query, retrieved chunk IDs/metadata, tool responses if any, expected 30-day answer) into the automated AI eval suite and require passing across `[N]` repeated trials alongside deterministic index/prompt checks. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |

## Verification Checklist Before Closing the Review

Prioritized checks required to move this document from **Draft** to **In review / Resolved**:

### 1. Immediate status & configuration
1. **Confirm current production behavior:** Run return-window queries against the live assistant (multiple trials) to verify whether 60-day answers are still being served; record UTC timestamp and replay rate.
2. **Capture exact runtime configuration:** Pull `[model snapshot]`, `[prompt version]`, `[tool schema / API version]`, `[index version]`, embedding model, cache TTL/version, sampling settings, and active guardrails for Monday–Thursday.
3. **Inspect deployed system prompt:** Confirm or rule out the hardcoded "60 days" prompt hypothesis in `[prompt version]` and check config history.

### 2. Root-cause isolation
4. **Pull retrieval logs for the 4 flagged tickets:** Record exact retrieved chunk IDs, source URLs, document versions/timestamps, and similarity scores; save one sanitized representative UTC trace.
5. **Check vector re-index & embedding pipeline logs:** Verify whether the re-index job ran after Monday's edit, check for Monday night stalls/errors/queue backlog, confirm old-chunk deletion or upsert behavior, and check cache invalidation.
6. **Audit all policy sources:** Record the exact UTC launch time of the 30-day policy doc and confirm no mirror, FAQ, PDF, or duplicate help-center entry still says 60 days.
7. **Isolate model vs. tool layers (if needed):** If logs show only 30-day content reached the model, check tool responses/schemas and model handling to isolate why 60 days was returned.

### 3. Impact & remediation
8. **Count total affected conversations:** Search conversation logs from Monday's launch UTC through current/mitigation UTC for 60-day return-window answers (reconcile against the 4 Support tickets).
9. **Check policy exceptions:** Confirm with Support/Operations whether any shoppers were issued 60-day policy exceptions or refunds based on assistant answers, and record count/exposure.
10. **Normalize timestamps to UTC:** Replace "Monday", "Monday night", and "Tuesday–Thursday" with verified 24-hour UTC timestamps (confirming source time zones).

### 4. Review closeout
11. **Complete metadata & causal analysis:** Fill `[incident ID]`, `[severity]`, `[author]`, `[incident commander]`, `[region]`, TTD/TTM/duration, and update the four causal lenses once hypotheses are confirmed or ruled out.
12. **Lock action items & regression eval:** Assign real owners, priorities, due dates, and tickets; confirm the permanent `Regression test` eval case is queued or landed.
13. **Check external-communication need:** Confirm whether a customer-facing summary (RFO) is required; if so, produce a separate redacted copy removing internal chunk/index details, ticket references, and customer PII, with no "never happen again" guarantees.
