# Draft Postmortem: LichenSearch Wrong Return-Window Answers

| Field | Value |
| :--- | :--- |
| **Status** | Draft — Open / Investigation Not Yet Complete |
| **Affected System** | LichenSearch help-center assistant |
| **Review Audience** | AI Team |
| **Policy Change Day** | Monday *(exact date/timestamp TBD)* |
| **Reported Ticket Window** | Tuesday–Thursday *(exact dates/timestamps TBD)* |
| **Current Production Status** | Unconfirmed (not yet verified whether the assistant is still returning 60 days) |
| **Severity** | TBD *(pending total scope, ongoing status, and policy-exception check)* |
| **Incident Owner / Reviewers** | TBD |

---

## Summary

Following Monday's update changing the return window from 60 days to 30 days, the LichenSearch help-center assistant told some shoppers that returns are accepted for 60 days. Support flagged **4 customer tickets** mentioning the 60-day answer, all received between Tuesday and Thursday. Although the updated 30-day policy document is live on the public help site, **root cause, total blast radius, active system versions, and customer-exception impact are not yet verified.**

> **Drafting note:** This draft is based solely on initial notes. Root cause, affected-conversation counts, and remediation actions must not be treated as final until the evidence gaps and verification checks below are completed.

---

## Draft Timeline (Early Notes Only)

Exact timestamps (including timezone) and conversation timestamps remain **TBD**.

| When | Event | Verification Status |
| :--- | :--- | :--- |
| Monday *(time TBD)* | Updated 30-day return policy launched; policy edit made. | Known (exact publish/edit times TBD) |
| Monday night *(unverified)* | Suspected stall in the embedding pipeline *(see Hypothesis 1)*. | **Unverified hypothesis** |
| Tuesday–Thursday *(times TBD)* | Support received 4 flagged customer tickets referencing a 60-day return-window answer from LichenSearch. *(Note: actual chat timestamps may fall earlier.)* | Known (ticket count only) |
| Current draft | Updated 30-day policy doc is confirmed live on the public help site; retrieval logs and re-index job status have **not** been checked yet. | Known |

---

## 1. What Is Known (Confirmed Facts)

- The **LichenSearch help-center assistant** gave incorrect **60-day** return-window answers to some shoppers after the updated **30-day** policy launched on Monday.
- **4 customer tickets** mentioning the 60-day answer were flagged by Support, all received between **Tuesday and Thursday**.
- The **updated 30-day return policy document is live** on the public help site.
- **Retrieval logs have not yet been inspected** to see which document chunks were returned for affected answers.
- **It has not yet been verified** whether the vector re-index job ran after Monday's policy edit.

---

## 2. What Is Still Unknown (Evidence Gaps)

- **Exact total number of affected conversations** (and unique shoppers), including conversations that did not generate a flagged Support ticket.
- **Current live behavior** — whether LichenSearch is still returning 60 days now or has already recovered.
- **Exact runtime versions** during the affected window:
  - Model snapshot
  - Prompt version
  - Index version
- **Whether any shoppers were issued policy exceptions** based on the incorrect 60-day answer (and, if so, how many and under what terms).
- **Exact timestamps** for the policy edit, any ingestion/index jobs, the affected conversations, and the 4 flagged tickets.
- **Whether the 4 tickets represent 4 distinct conversations/shoppers** or include duplicates.

---

## 3. Unverified Hypotheses (Root-Cause Candidates)

None of the following have been confirmed or ruled out. Evidence checks are required for each before assigning root cause.

| ID | Hypothesis (from early notes) | Status | How to Confirm or Refute |
| :--- | :--- | :--- | :--- |
| **H1** | **Embedding pipeline stalled on Monday night**, leaving the updated 30-day policy unembedded / unindexed. | Unverified | Inspect ingestion and embedding job logs from Monday through Thursday: confirm whether a run triggered after Monday's edit, whether it succeeded/stalled/failed, and when the 30-day chunk first entered the index. |
| **H2** | **The old 60-day chunk remained cached with a higher similarity score** and continued to be retrieved ahead of (or instead of) the 30-day chunk. | Unverified | Check retrieval logs for the affected conversations to inspect returned chunk IDs, source URLs, timestamps, similarity scores, and whether any retrieval/embedding cache served stale entries. Confirm whether the old 60-day chunk is still present or active in the index. |
| **H3** | **The system prompt still mentions 60 days**, causing the model to state 60 days regardless of retrieved context. | Unverified | Pull the exact prompt version active during each affected conversation and inspect the full rendered prompt (system prompt and any injected instructions) for hardcoded "60" / return-window text. |

### Additional Causes Worth Ruling Out (Not Yet Proposed in Early Notes)

To avoid anchoring solely on H1–H3, briefly rule out:
- **Other live help-center pages or FAQ entries** that still reference 60 days (separate from the main policy doc).
- **Response-level caching** or **few-shot examples / tool outputs** still containing 60-day phrasing.
- **Index/environment mismatch** (e.g., the re-index updated a different index or namespace than the one LichenSearch queries).

---

## 4. What to Check Before Closing the Review

Owners and target dates are left **TBD** for assignment during triage.

### A. Immediate Live-Behavior & Containment Check
- [ ] Verify whether LichenSearch currently answers return-window queries with **30 days** or **60 days** across representative phrasings (Owner: TBD).
- [ ] Confirm whether temporary mitigation is needed while root cause is investigated (e.g., re-run index, purge stale cache, or update prompt — only after confirming which layer is stale) (Owner: TBD).

### B. Scope & Customer Impact
- [ ] Link the **4 flagged Support tickets** to their exact conversation IDs, timestamps, and customer records; check for duplicates (Owner: TBD).
- [ ] Query all LichenSearch conversations from Monday onward for return-window queries and responses referencing "60 day" / "60-day" (plus related variants) to establish the **total affected conversation count** and **true incident window** (Owner: TBD).
- [ ] Check with Support / Operations whether **any shoppers were issued policy exceptions** due to the 60-day answer, and record the outcome/owner for follow-up if needed (Owner: TBD).

### C. System Versions & Evidence Capture
- [ ] Record the exact **model snapshot** used during the affected window (Owner: TBD).
- [ ] Record the exact **prompt version** (and any prompt-change history around Monday) (Owner: TBD).
- [ ] Record the exact **index version** serving production traffic from Monday onward (and confirm it matches the index targeted by the re-index job) (Owner: TBD).
- [ ] Capture **retrieval logs** for the 4 flagged tickets (and a sample of any additional affected conversations): query text, returned chunk IDs, chunk text/version/timestamps, similarity scores, and cache-hit indicators (Owner: TBD).

### D. Hypothesis Resolution
- [ ] **H1:** Confirm whether the vector re-index / embedding job triggered after Monday's policy edit, completed, stalled, or errored (Owner: TBD).
- [ ] **H2:** Confirm whether the old 60-day chunk remained in the index or a cache, and compare its similarity score against the 30-day chunk (Owner: TBD).
- [ ] **H3:** Confirm whether the active system prompt (or any included prompt template) contained "60 days" (Owner: TBD).
- [ ] Rule out secondary stale documents, response caches, few-shot examples, or index/namespace mismatches (Owner: TBD).

### E. Review Exit Criteria (Required to Move from Draft to Closed)
Before closing this postmortem, the AI team should have:
1. **Verified timeline** with exact timestamps (policy edit, fault onset, detection, mitigation/resolution).
2. **Final blast-radius numbers** (total affected conversations, unique shoppers, and whether policy exceptions were issued).
3. **Confirmed versions** (model snapshot, prompt version, index version).
4. **Evidence-backed root cause** (with H1–H3 each explicitly marked *Confirmed*, *Contributing*, or *Ruled Out* using logs/artifacts).
5. **Follow-up action items** with owners and due dates drafted **after** root cause is verified (do not lock in preventive fixes until the failing layer is proven).
6. **Severity classification and sign-off** from AI Team and Support stakeholders.
