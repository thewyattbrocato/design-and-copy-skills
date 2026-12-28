Before publishing, this draft has a few factual contradictions, an unexplained DNS timing gap, stale action items, and a bug in one of the proposed fixes.

### 1. Fix Contradictions & Ambiguities
- **Title contradicts the body:** `"After DNS TTL Change"` implies lowering the TTL caused the outage, when the issue was cutting over *without* lowering the 600 s TTL (and terminating `blue` early). Rename it to reflect the cutover/premature pool termination (e.g., *API Gateway 502s During Blue/Green Cutover With Stale 600 s DNS Cache*).
- **Summary vs. Timeline disagree on recovery:** The Summary says *"Returning traffic to the blue pool restored normal 2xx rates,"* while 07:20 says on-call *"started a replacement `blue` listener on the previous IP"* and 07:24 says *"cutover paused."* Clarify whether DNS was actually reverted to `blue`, or whether `green` stayed active while a temporary `blue` listener caught stale-cache traffic.
- **Unresolved end state:** Status is `Resolved`, yet 07:24 ends with `cutover paused`. Document the current production state (which pool is live in DNS, whether the replacement `blue` listener is still up, and what remains to finish or fully roll back the cutover).
- **Edge resolvers vs. clients:** Summary and Trigger blame *edge resolvers*, while 07:12 says *clients* caching the old record received HTTP 502s. Clients connecting directly to an old origin IP wouldn't normally receive an API gateway 502—clarify which layer resolved DNS and emitted the 502s.
- **Confusing 07:05 phrasing:** *"switched the origin DNS record from `green` prep to active"* reads awkwardly; say it switched the active origin DNS record from `blue` to `green` (or promoted `green` to active).

### 2. Resolve Technical & Timing Gaps
- **Stale hits lasted past the 600 s TTL:** DNS switched at **07:05** with a 600 s (10 min) TTL, so compliant caches should have expired by **07:15**. Yet stale-IP hits were still seen at **07:16**, rollback ran at **07:20** (15 min post-cutover), and recovery wasn't until **07:24** (19 min post-cutover). Explain why (authoritative propagation lag, non-compliant/chained resolvers, internal edge caching, or keep-alive reuse)—and verify whether *"restored traffic in 4 minutes"* was really the rollback script alone rather than ongoing TTL decay.
- **GC-310 has a DNS edge case and unclear scope:** Checking `live DNS TTL <= 60 s` and waiting `2x live TTL` (2 min) still fails if the TTL was lowered from 600 s to 60 s right before cutover—caches still hold the *previous* 600 s TTL until it expires. The guard needs to track or wait out the **prior** TTL. Also clarify which "wait time" GC-310 means (pre-cutover TTL propagation wait vs. post-cutover pool-drain wait) and how `2x live TTL` relates to GC-311's 30-minute warm window.
- **Missing root cause:** The section is titled *Root Cause and Contributing Factors*, but lists only `Trigger` plus two contributing factors. It doesn't explain *why* the 600 s TTL wasn't lowered before 07:05 (skipped manual step? silent automation failure?) or *why* the drain delay was 7 minutes when the default TTL is 10 minutes.
- **Unclear "drained" behavior:** At 07:12, `blue` was *"drained and terminated"* while still serving traffic (~4.2%). State what draining actually did (e.g., fixed timer with no active-request gate).
- **Unsubstantiated data-integrity claim:** *"No data was lost or corrupted"* needs supporting evidence—especially if failed writes returned 502s (retry safety?) or both `blue` and `green` served traffic during the overlap.

### 3. Update Action Items (Blocking Before Publish)
- **Past-due dates with no status:** Today is **2026-12-26**—`GC-312` (**2026-12-01**, 25 days ago) and `GC-310`/`GC-311` (**2026-12-04**, 22 days ago) are all overdue, with no `Status` column. Add statuses (and actual completion dates or revised ETAs) before publishing.
- **No individual owners:** All three rows list `Edge Infra` rather than a named DRI.
- **Misaligned `Type` labels:**
  - `GC-311` (keep old pool warm 30 min) is **Mitigate**, not `Prevent`—it cushions impact after a bad TTL cutover rather than preventing one.
  - `GC-312` (manual pre-flight TTL check) is **Prevent** (manual/interim), not `Mitigate`.
- **Priority vs. due-date inversion:** P2 (`GC-312`, due Dec 1) precedes both P1s (`GC-310`/`GC-311`, due Dec 4). If it's an interim stopgap before `GC-310` lands, note that (and whether it retires afterward).
- **Missing follow-ups:** Consider adding actions for: (1) a **traffic-aware drain gate** (don't terminate the old pool until origin RPS/connections hit ~0), (2) investigating the >10-minute stale-cache tail, (3) cleaning up the temporary `blue` listener / finishing the paused cutover, and (4) verifying the new cutover guard (e.g., staging test with TTL > 60 s).
- **Plain-text ticket IDs:** Link `GC-310`, `GC-311`, and `GC-312` to the tracker.

### 4. Fill Missing Context & Postmortem Hygiene
- **Quantify impact:** State whether `4.2%` is the average or peak over 07:12–07:24, include total request/error counts, affected endpoints/customers, and the normal baseline 5xx rate (to confirm `<0.1%` means full recovery). With those numbers, confirm `SEV-3` matches your severity rubric.
- **Complete the timeline and roles:** Incident Commander **Lee Okafor** never appears in the timeline (note who declared the incident, approved rollback, and closed it). Record what triggered the 07:05 cutover (job/run ID or schedule) and what happened between 07:16 and 07:20.
- **Add *What Didn't Go Well* / *Where We Got Lucky*:** Note the fragile rollback dependency (re-binding the previous IP only worked because it hadn't been reassigned/reclaimed).
- **Evidence links & minor checks:**
  - Link the 5xx alert, metrics/edge-log charts, and cutover/rollback run logs.
  - Confirm `api.gorsecloud.example` isn't an unreplaced placeholder before publishing.
  - At 07:14, consider noting the alert fired *right at* (rather than *"within"*) its 2-minute evaluation window, and explicitly list TTD/TTA/TTM (`2m` / `2m` / `12m`) if your wiki template tracks them.
