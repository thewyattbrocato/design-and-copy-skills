Here is a draft postmortem grounded strictly in your early notes, with unverified items left as `Unknown` or `TBD` so nothing is assumed before investigation.

---

# Draft Postmortem: LichenSearch Return-Window Policy Mismatch (60-Day vs. 30-Day)

| Field | Value |
| --- | --- |
| **Status** | Draft — Under Investigation (not ready to close) |
| **System** | LichenSearch help-center assistant |
| **Draft date** | 2026-12-26 |
| **Policy launch** | Monday (exact timestamp TBD) |
| **Reported ticket window** | Tuesday–Thursday (receipt dates; exact conversation timestamps TBD) |
| **Current live status** | Unknown (not yet verified whether 60-day answers are still occurring) |
| **Severity** | TBD (pending total blast radius and policy-exception impact) |
| **Confirmed ticket count** | 4 Support-flagged tickets mentioning the 60-day answer (lower bound; total affected conversations unknown) |
| **Model snapshot** | Unknown |
| **Prompt version** | Unknown |
| **Index version** | Unknown |
| **Owner / Reviewers** | TBD |
| **Linked tickets / logs** | TBD |

## Summary

After an updated 30-day return policy launched on Monday, the LichenSearch help-center assistant gave some shoppers outdated 60-day return-window answers. Support flagged 4 customer tickets received between Tuesday and Thursday mentioning the 60-day answer, and the updated 30-day policy doc is confirmed live on the public help site. Root cause, runtime versions, containment status, total affected conversations, and policy-exception impact are all unverified; retrieval logs and post-edit vector re-index status have not yet been checked. This review cannot close until the checks below are completed.

## Timeline (Early Notes)

| Timeframe | Event / Observation | Evidence status |
| --- | --- | --- |
| Monday | Updated 30-day return policy launched (exact edit/publish time TBD) | Confirmed (public site doc live; exact time unknown) |
| Monday night | Suspected embedding pipeline stall | Unverified hypothesis |
| Tuesday–Thursday | 4 customer tickets mentioning the 60-day answer received by Support (conversation dates may be earlier) | Confirmed (from Support flag; ticket IDs TBD) |
| Current | Retrieval logs checked? Re-index verified? Live behavior tested? | Not yet done |

## What Is Known (Confirmed Facts)

- The updated 30-day return policy launched on Monday and is currently live on the public help site.
- Support flagged **4 customer tickets** received between Tuesday and Thursday mentioning that the assistant gave a **60-day** return-window answer.
- Those 4 tickets establish a confirmed signal, not a complete count of affected shoppers or conversations.
- Retrieval logs have **not** yet been inspected to confirm which document chunks were returned.
- Vector re-index job execution after Monday's policy edit has **not** yet been verified.

## What Is Unknown (Open Gaps)

- **Live status:** Whether the assistant is still returning 60-day answers now.
- **Total blast radius:** Exact number of affected conversations and unique shoppers since Monday (including shoppers who did not open a ticket or described the window without writing "60 days").
- **Exact timestamps:** When the 30-day policy went live/was edited on Monday, and when each of the 4 flagged conversations actually occurred.
- **Retrieval & indexing state:** Which document chunks and scores were returned for the bad answers, and whether/when the vector re-index job ran and completed after Monday's edit.
- **Runtime configuration & versions:** Exact model snapshot, system prompt text/version, and vector index version active during the affected window.
- **Customer & policy impact:** Whether any shoppers were promised or issued policy exceptions based on the 60-day answer, and whether ticket links/transcripts are attached.
- **Corpus scope:** Whether any other public or indexed help-center documents, FAQs, or snippets still state 60 days.

## Hypotheses (Unverified)

### Raised in early notes

| # | Hypothesis | Evidence that would confirm it | Evidence that would refute it |
| --- | --- | --- | --- |
| 1 | The embedding pipeline stalled on Monday night | Job/pipeline logs show a stall, failure, timeout, or missed run on/after Monday, and index version/timestamps predate the policy edit | Job logs show a completed, error-free run after Monday's edit with the updated 30-day doc embedded and committed to the active index |
| 2 | An old 60-day chunk stayed cached with a higher similarity score | Retrieval/cache logs show a cached 60-day chunk being served and outranking the 30-day chunk during the affected window | Logs show no cache hit on an old chunk, no 60-day chunk retrieved, or updated 30-day chunk absent from the index altogether |
| 3 | The system prompt still mentions 60 days | Active prompt version/text deployed during the affected window contains hardcoded 60-day language | Active prompt version/text contains no return-window duration or explicitly reflects 30 days |

### Additional possibilities to rule out (not in early notes)

- **Partial re-index / stale-chunk retention:** The re-index ran for the new doc, but the old 60-day chunk was not deleted, tombstoned, or superseded, leaving both versions competing in retrieval.
- **Secondary legacy content:** Another indexed document, FAQ, or policy summary (outside the updated main policy doc) still references 60 days.
- **Upstream response/semantic caching:** A full-response cache, semantic cache, or app/CDN cache served a pre-Monday 60-day answer without running retrieval.
- **Retrieval miss or fallback:** Queries failed to retrieve the policy doc and the assistant answered from outdated model prior knowledge (parametric memory).
- **Routing / version filter mismatch:** A tenant, locale, environment, or index-alias filter pointed the assistant at a pre-Monday index or doc snapshot.

## What to Check Before Closing the Review

| Area | Check | Evidence needed | Owner | Status |
| --- | --- | --- | --- | --- |
| **Containment** | Test the live LichenSearch assistant with return-window queries now | Current timestamped outputs showing whether 60-day answers still occur; mitigation step if live | TBD | Not checked |
| **Blast radius** | Query all conversation logs from Monday to present for return-window topics (including phrasing variants like `60`, `sixty`, `two months`, `return`) | Total count of conversations and unique shoppers given the 60-day answer, plus exact start/end timestamps | TBD | Not checked |
| **Retrieval logs** | Pull full retrieval traces for the 4 flagged tickets (and any additional affected conversations) | Returned chunk IDs, source URLs/doc IDs, similarity scores, reranker output, and cache-hit flags | TBD | Not checked |
| **Pipeline & re-index** | Verify Monday's embedding/ingestion and vector re-index jobs | Job run IDs, start/end timestamps, exit status/errors, doc diff ingested, and whether old chunks were removed/superseded | TBD | Not checked |
| **Prompt & model state** | Capture active runtime metadata for the affected window | Exact model snapshot, system prompt text/version (and git/config diff), index version/alias, and retrieval config | TBD | Unknown |
| **Cache state** | Check embedding/chunk cache and any semantic/response cache configs and TTLs | Cache hit/miss records for affected conversations and invalidation behavior on policy edits | TBD | Not checked |
| **Corpus audit** | Search the full help-center corpus and indexed store for remaining `60-day` / `60 day` / `two-month` references | Audit result listing any stale docs/FAQs/snippets or confirming none exist | TBD | Not checked |
| **Customer & policy impact** | Review the 4 flagged tickets (linked) and any newly identified conversations with Support/Ops | Count of shoppers promised or issued policy exceptions, plus decision on customer follow-up | TBD | Unknown |

## Candidate Follow-Ups (Conditional — TBD After Root Cause)

Do not finalize engineering fixes until the root cause is confirmed. Likely candidates depending on findings:

- **If pipeline/re-index stalled or failed:** Add failure/staleness alerting and verify recovery runbooks for policy-doc updates.
- **If stale chunks or caches persisted:** Ensure doc updates invalidate caches and delete/supersede prior chunks atomically before swapping the active index version.
- **If prompt hardcoded policy terms:** Remove policy values from system prompts (or couple prompt changes to policy-launch checklists) and log prompt version on every conversation.
- **If duplicate/legacy docs existed:** Consolidate or lint indexed content for conflicting policy durations on launch.
- **Cross-cutting (once exact versions are captured):** Add a post-policy-edit regression check / eval confirming return-window queries cite the updated 30-day policy and do not surface 60-day language.

## Closure Criteria

This postmortem may move from `Draft — Under Investigation` to `Closed` only when:

1. Live behavior is confirmed to return the 30-day policy consistently (containment verified).
2. Root cause is confirmed from logs/artifacts (not inferred), and the remaining hypotheses are explicitly marked refuted or contributing factors.
3. Exact model snapshot, prompt version, index version, and ticket links are filled in.
4. Total affected conversation count and exact incident time window are documented.
5. Support/Ops has confirmed whether any policy exceptions were issued and recorded any customer follow-up decision.
6. Final corrective action items have owners and target dates, scoped to the confirmed root cause.

---

If you share the retrieval traces, re-index job logs, or ticket count once pulled, I can update this draft to lock in the root cause, timeline, and targeted action items.
