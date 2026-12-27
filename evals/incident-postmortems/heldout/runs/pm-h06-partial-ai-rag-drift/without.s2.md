# Draft Postmortem: LichenSearch Help-Center Return-Window Answers

> **Status:** Draft — Investigation Open (root cause and full impact unconfirmed)  
> **System:** LichenSearch help-center assistant  
> **Incident Summary:** Assistant told some shoppers returns are accepted for 60 days instead of the updated 30-day policy launched Monday.  
> **Reported Window:** Tuesday–Thursday (following Monday's policy launch; exact timestamps and timezone TBD)  
> **Severity:** TBD (pending total conversation count, current reproduction check, and exception impact)  
> **Owner / Reviewers:** TBD — AI team review  
> **System Versions:** Model snapshot: `TBD` | Prompt version: `TBD` | Index version: `TBD`

---

## Executive Summary

Between Tuesday and Thursday, Support flagged 4 customer tickets in which the LichenSearch help-center assistant gave shoppers a 60-day return window instead of the updated 30-day policy that launched Monday. The updated 30-day return policy doc is confirmed live on the public help site, but retrieval logs, re-indexing job status, active prompt/index/model versions, total affected conversations, and shopper policy-exception outcomes have not yet been verified. This draft captures only what is currently known, separates unconfirmed hypotheses, and lists the checks required before finalizing root cause, remediation, and closure.

---

## Known Facts

- **Observed error:** The LichenSearch help-center assistant gave some shoppers a 60-day return-window answer instead of the updated 30-day policy.
- **Policy launch and live source:** The updated 30-day return policy launched Monday, and the updated policy document is live on the public help site.
- **Support-flagged tickets:** Support flagged 4 customer tickets mentioning the 60-day answer, all received between Tuesday and Thursday.
- **Retrieval logs not yet checked:** The team has not inspected retrieval logs to see which document chunks were returned for affected responses.
- **Re-index job not yet verified:** The team has not confirmed whether the vector re-index job ran after Monday's policy edit.
- **Missing version and impact data:** Exact total affected conversations, exact model snapshot, prompt version, index version, and whether any shoppers were issued policy exceptions are currently unknown.

### Confirmed Timeline (Early Notes Only)

| Time Window | Confirmed Event | Details Still Needed |
| --- | --- | --- |
| Monday | Updated 30-day return policy launched; updated doc is live on the public help site | Exact launch and doc-edit timestamp (with timezone) |
| Tuesday–Thursday | Support received and flagged 4 customer tickets mentioning the 60-day answer | Exact ticket/conversation timestamps; whether earlier or later instances exist |
| Current review | Draft postmortem opened from early notes | Confirmation of whether the assistant is still returning 60-day answers |

*(Monday-night pipeline activity is intentionally excluded from the confirmed timeline until logs are checked; see Hypotheses below.)*

---

## Impact & Scope

- **Confirmed minimum:** 4 Support-flagged customer tickets received between Tuesday and Thursday. This is a flagged-ticket count only, **not** the total number of affected conversations.
- **Still unknown:**
  - Exact total number of affected conversations (including unflagged tickets, shoppers who did not open a ticket, and any chats outside Tuesday–Thursday).
  - Whether the assistant is still returning the 60-day answer right now.
  - Whether any shoppers were promised or issued policy exceptions (and any resulting operational or financial impact).

---

## Hypotheses (Unconfirmed)

No root cause has been confirmed. Each hypothesis below comes from early notes and remains open until supported or ruled out by direct evidence.

| # | Hypothesis | Evidence Needed to Confirm | Evidence Needed to Rule Out | Status |
| --- | --- | --- | --- | --- |
| H1 | Embedding pipeline stalled on Monday night | Job/pipeline logs showing a stall, failure, or missing completion after Monday's policy edit, leaving updated content unembedded | Completed pipeline run after Monday's edit with updated 30-day doc chunks embedded and upserted to the active index | Unverified |
| H2 | Old 60-day chunk remained cached with a higher similarity score | Retrieval logs/cache inspection showing a stale 60-day chunk served from cache or outscoring the new 30-day chunk | Logs showing no stale cache hit and no 60-day chunk present or outranking the 30-day chunk at the time of affected responses | Unverified |
| H3 | System prompt still mentions 60 days | Active prompt version (at the time of affected chats) containing a 60-day return-window reference | Active prompt version inspected and confirmed to contain no 60-day reference (and prompt change history matches Monday's launch) | Unverified |

*Note: Treat H1–H3 as starting hypotheses rather than an exhaustive list. Multiple factors could also contribute together (for example, a stale index entry alongside a prompt reference).*

---

## Checklist Before Closing the Review

Final root cause, remediation, and preventive actions should wait until these checks are complete and linked to evidence.

### 1. Current Status & Containment
- [ ] Check whether the assistant is still giving 60-day return-window answers on current test queries and recent live conversations.
- [ ] Record whether any temporary containment action is needed or already taken (Owner: `TBD`).

### 2. Version & Configuration Capture
- [ ] Record the exact **model snapshot** serving LichenSearch conversations since Monday (and note any changes during the week).
- [ ] Record the active **prompt version** since Monday and check the full system prompt text for any mention of `60` days or outdated policy language.
- [ ] Record the active **index version** serving live traffic since Monday and its last successful update timestamp.

### 3. Pipeline, Index & Cache Checks (Tests H1 & H2)
- [ ] Confirm whether the vector re-index job ran after Monday's policy edit, and whether it succeeded end to end.
- [ ] Inspect embedding pipeline logs from Monday night onward for stalls, errors, retries, or skipped documents.
- [ ] Check the active index and retrieval cache to see whether the old 60-day chunk still exists, whether it was cached, and how its similarity score compares to the new 30-day chunk.

### 4. Retrieval & Conversation Log Audit
- [ ] Pull retrieval logs for all 4 Support-flagged tickets to record returned document chunks, similarity scores, cache status, and prompt/index versions used.
- [ ] Scan all assistant conversations since Monday's policy launch for 60-day return-window answers to establish the **exact total number of affected conversations** and exact first/last observed timestamps.

### 5. Customer & Support Impact
- [ ] Confirm with Support whether any additional tickets were missed beyond the 4 flagged.
- [ ] Confirm whether any shoppers were issued or promised 60-day policy exceptions, and capture how exceptions will be handled if found.

### 6. Closeout Decisions (Complete After Evidence Review)
- [ ] Promote confirmed cause(s) — and explicitly mark ruled-out hypotheses — with links to log excerpts, job runs, and version diffs.
- [ ] Define corrective and preventive actions tied to the confirmed root cause(s) (with an owner and target date for each).
- [ ] Set final incident severity and record whether follow-up verification passed after the fix.

---

## Open Questions for Team Review

1. Who owns each investigation check above (logs, pipeline/index, prompt/model metadata, and Support exception confirmation)?
2. What exact calendar dates and timezone correspond to Monday's policy launch and the Tuesday–Thursday ticket window so log queries use consistent bounds?
3. If additional affected shoppers or issued exceptions are found, who decides on customer follow-up and policy handling?

---

### Post-Investigation Section Stubs *(Populate Before Finalizing)*

- **Confirmed Root Cause(s) & Contributing Factors:** `TBD — pending checklist items 2–4`
- **What Went Well / Detection Gaps:** `TBD`
- **Corrective & Preventive Action Items:** `TBD — add only after root cause is confirmed (Owner | Due Date | Verification Criteria)`
