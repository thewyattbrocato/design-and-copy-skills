# Draft Postmortem: LichenSearch Wrong Return-Window Answers

| Field | Value |
| --- | --- |
| **Incident ID** | `[incident ID]` |
| **Date opened** | `[date UTC]` |
| **Severity** | `[severity]` |
| **Status** | Draft — pending log verification and root-cause confirmation |
| **Service / Region** | LichenSearch help-center assistant (`[region / environment]`) |
| **Author** | `[author]` |
| **Incident Commander** | `[incident commander]` |
| **Audience** | Internal — AI team review |

## Summary

Following Monday's launch of an updated 30-day return policy (`[date / time UTC]`), the LichenSearch help-center assistant told some shoppers that returns are accepted for 60 days. Support flagged 4 customer tickets mentioning the 60-day answer, all received between Tuesday and Thursday (`[dates / times UTC]`). The updated 30-day return policy document is confirmed live on the public help site, but retrieval logs, vector re-index status, system configuration versions, total affected conversations, and whether any policy exceptions were issued have not yet been verified. Current mitigation status is `[active / mitigated — mitigation timestamp UTC pending]`, and root cause remains unconfirmed.

## Configuration and Trace Snapshot

Exact runtime state during the failing responses has not been pulled yet. Fill every placeholder from logs before review sign-off.

| Field | Value |
| --- | --- |
| **Model and snapshot ID** | `[model snapshot]` |
| **Prompt / instruction version** | `[prompt version / commit hash]` |
| **Tool schema & API versions** | `[tool schema / API versions — or confirm N/A if retrieval-only]` |
| **Retrieval / index version** | `[index version / embedding model / cache version]` |
| **Runtime guardrails** | `[freshness gate, grounding check, fallback rules — or note if unset]` |
| **Sampling / determinism settings** | `[sampling settings from logs — do not guess]` |
| **Observed replay rate** | `[X of Y identical trials — not yet run]` |

**Representative trace:** `[pending — attach one verified failing run in UTC: shopper prompt, retrieved chunk IDs + timestamps + similarity scores + cache hit/miss state, exact prompt/policy context sent to the model, tool calls if any, and final assistant reply. Redact customer PII if shared outside the engineering incident channel.]`

> **Nondeterminism note:** Once a failing trace is reproduced, evaluate any fix across repeated identical trials and deterministic checks (retrieval/cache/config assertions). A single passing replay does not prove the fix works.

## Impact (Known vs. Unknown)

| Dimension | Confirmed (from early notes) | Pending / Unknown |
| --- | --- | --- |
| **Flagged Support tickets** | 4 customer tickets mentioning the 60-day return-window answer, received Tuesday–Thursday | `[ticket IDs]`; exact receipt timestamps and time zone `[unverified]` |
| **Total affected conversations** | At least the interactions behind the 4 flagged tickets | `[affected conversation count]` across all LichenSearch sessions |
| **Impact window & duration** | Tickets span Tuesday–Thursday (relative to Monday policy launch) | `[start UTC]` to `[end UTC]` (`[duration]`) |
| **Policy exceptions / financial impact** | None verified yet | `[exceptions count / dollar exposure]` — unknown whether any shoppers were granted 60-day returns |
| **Current recovery status** | Not yet reported | `[ongoing / mitigated / resolved — verified recovery timestamp UTC]` |

*Time-zone note:* Early notes reference "Monday," "Monday night," "Tuesday," and "Thursday" without calendar dates or time zones. Do not convert or assume exact dates/hours until pulled from logs and Support tickets in 24-hour UTC.

## Timeline (24-hour UTC)

Verified events only. Unconfirmed failure theories are intentionally kept out of this log and listed under **Open hypotheses** below.

| Time (UTC) | Event | Status / Source |
| --- | --- | --- |
| `[Monday — date / time UTC]` | Updated 30-day return policy launched (`[verify exact policy edit and publish timestamps UTC]`). | Verified event; exact UTC pending |
| `[Monday night — date / time UTC]` | Vector re-index / embedding pipeline execution status after policy edit. | **Not yet checked** (verification gap, not a confirmed failure) |
| `[Tuesday–Thursday — dates / times UTC]` | Support received 4 customer tickets mentioning the 60-day return-window answer (`[ticket IDs]`). | Verified fact (Support report); exact UTC and time zone `[unverified]` |
| `[detection time UTC]` | Issue flagged by Support for AI team review (`[channel / alert]`). | `[pending]` |
| `[mitigation time UTC]` | Interim mitigation, cache purge, or fix applied (`[details]`). | `[pending]` |
| `[post-incident check UTC]` | Retrieval logs and re-index job run history inspected. | Not yet performed |

## Detection, Response, and Recovery

- **How detected:** Support escalation (4 customer tickets flagged between Tuesday and Thursday). No automated policy-freshness or answer-drift alert is reported (`[confirm whether any monitoring exists]`).
- **Time to detect (TTD):** `[pending — requires first failing conversation UTC and detection UTC]`
- **Time to mitigate (TTM):** `[pending — requires detection UTC and confirmed mitigation UTC]`
- **Response gaps visible so far:** At the time of these notes, retrieval logs and vector re-index job logs had not been checked, and no exact config versions (model, prompt, index) were attached.

## Causal Analysis: Confirmed Facts vs. Open Hypotheses

*Framing:* This review evaluates system behavior and missing controls (sync gates, cache invalidation, prompt drift checks, monitoring), not individual error. Do not label the cause "the model hallucinated" until retrieval, caching, source data, and prompt layers are checked.

- **Trigger:** Policy update from a 60-day to a 30-day return window launched Monday (`[exact edit/publish time UTC]`).
- **Root-cause layer(s):** Unconfirmed.

### AI / RAG Layer Isolation

| Layer | Confirmed facts | Open hypotheses (unconfirmed) | Not yet checked / to verify |
| --- | --- | --- | --- |
| **1. Source data** | Updated 30-day return policy doc is live on the public help site. | — | Whether any duplicate, archived, or regional 60-day policy page remains published or crawlable. |
| **2. Indexing, retrieval & caching** | None yet. Retrieval logs and re-index job status have **not** been checked. | (a) Embedding pipeline stalled on Monday night. (b) Old 60-day chunk stayed cached and/or scored higher on similarity than the 30-day chunk. | Re-index job run/completion logs post-Monday; retrieved chunk IDs, timestamps, scores, and cache hit/miss state for the 4 tickets. |
| **3. Prompt & instructions** | None yet. | System prompt may still mention 60 days. | Exact `[prompt version]` and full prompt text for any hardcoded return-window rules or conflicting instructions. |
| **4. Model behavior** | None yet. | — | Only evaluate after inspecting layers 1–3: given the exact prompt and retrieved chunks, whether the model misread or blended conflicting policy terms. |
| **5. Tool contract & permissions** | None yet. | — | Whether LichenSearch uses any live policy tool/API (vs. RAG-only) and whether tool descriptions reference legacy terms. |
| **6. Runtime guardrails & budgets** | None yet. | — | Whether chunk-freshness cutoffs, cache TTLs, or deterministic policy-value checks exist in runtime. |
| **7. Eval & monitoring coverage** | Issue surfaced via 4 Support tickets (Tuesday–Thursday). | — | Whether post-policy-edit canary queries, index-staleness alerts, or return-window drift checks exist. |
| **8. Human review & fallback** | None yet. | — | Whether responders can purge policy cache entries or switch return-window answers to a link-only/live-doc fallback without waiting for a full re-index. |

### Contributing-Factor Lenses (complete once logs are verified)

- **Prevention:** `[pending — why did stale policy data or prompt text remain reachable after Monday's policy update?]`
- **Detection:** `[pending — why did no automated check catch the 60-day answer before 4 Support tickets arrived?]`
- **Mitigation:** `[pending — what slowed inspection of retrieval/index state or interim correction?]`
- **Recovery / blast radius:** `[pending — how wide was the affected conversation window and were exceptions issued?]`

## What Went Well (and Where Luck Helped)

- **Confirmed:** The updated 30-day return policy doc is live on the public help site. Support identified and grouped 4 tickets referencing the 60-day answer, surfacing the issue for AI team review.
- **Pending / lucky breaks:** `[note any controls or fortunate factors confirmed during review, separately so lucky breaks are not treated as permanent safeguards]`

## Preliminary Action Items

Finalize scope and remove conditional tags once the failing layer(s) are confirmed. Every item must have a concrete binary deliverable before moving out of `Draft`.

| Type | Action | Owner | Priority | Due | Ticket |
| --- | --- | --- | --- | --- | --- |
| `Mitigate` | Verify whether LichenSearch currently returns 60-day answers; if active, apply an interim override, cache purge, or fallback directing return-window queries to the live 30-day policy page and record `[mitigation timestamp UTC]`. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Mitigate` | Pull all conversations mentioning 60-day returns from Monday through mitigation, reconcile with Support on whether any policy exceptions were issued, and log `[affected count]` and `[exceptions count]`. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Detect` | Add an automated post-policy-publish synthetic query check for return-window questions that fails or alerts `[alert destination]` on `[threshold / window]` whenever the response cites a superseded window or retrieves a chunk older than the published doc version. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Prevent` | *(If Layer 2 confirmed)* Require vector re-index completion check and targeted cache invalidation for superseded policy chunk IDs on help-center policy publishes before marking the sync healthy. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Prevent` | *(If Layer 3 confirmed)* Remove hardcoded return-window numbers from the system prompt (source from retrieved policy doc or single versioned config) and add a CI check rejecting hardcoded policy-day literals in prompt templates. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |
| `Regression test` | Once the failing trace is confirmed, freeze the sanitized shopper input, retrieved context snapshot, tool output (if any), and expected 30-day policy answer into a permanent automated eval case; run across multiple identical trials (`[pass threshold across Y trials]`) alongside deterministic retrieval/config checks before closing. | `[owner]` | `[priority]` | `[due date]` | `[ticket]` |

## Verification Checklist Before Closing the Review

1. **Containment status:** Confirm whether wrong 60-day answers are still being served right now; apply interim mitigation if active and record `[mitigation timestamp UTC]`.
2. **Retrieval logs & re-index job:** Inspect retrieval logs for all 4 flagged tickets (returned chunk IDs, doc URLs/versions, timestamps, similarity scores, cache hit/miss state). Verify whether the embedding/re-index job ran and completed after Monday's policy edit, and confirm whether old 60-day chunks remain indexed or cached.
3. **Configuration snapshot:** Record exact pinned `[model snapshot]`, `[prompt version]` (search full prompt text for "60"), `[index version]` / embedding model, tool schemas (if any), runtime guardrails, and sampling settings.
4. **Total blast radius & UTC timeline:** Query all LichenSearch conversations from Monday's policy launch through mitigation for 60-day return-window answers to determine `[affected conversation count]`. Normalize Monday launch, ticket receipts, detection, and mitigation times to 24-hour UTC.
5. **Source-data audit:** Check the public help site and ingestion source for any leftover, archived, duplicate, or regional 60-day return-policy copy still reachable by the indexer.
6. **Policy exceptions & customer impact:** Confirm with Support whether any shoppers across the 4 tickets (and any additional affected conversations found) received 60-day return exceptions or open disputes; record `[exceptions count / financial impact]`.
7. **Multi-trial replay check:** Reproduce a confirmed failing trace (`[X of Y trials]`) and re-run across multiple trials after the fix is applied; do not close on a single passing replay.
8. **Review metadata & external check:** Fill in Incident ID, severity, author, incident commander, action-item owners/priorities/due dates/tickets, and confirm whether an external/customer-facing summary is needed (if so, draft separately and redact internal diagnostics, ticket IDs, and customer PII).
