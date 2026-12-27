Here is what needs fixing before publishing, ordered from factual/technical blockers down to gaps and wording cleanups.

---

### 1. Factual & Technical Contradictions (Fix First)

- **The title misstates what happened.**
  `API Gateway 502s After DNS TTL Change` implies a TTL change caused the outage. The timeline says the opposite: the 600 s TTL was *not* lowered to 60 s before a blue/green DNS cutover, and the old `blue` pool was terminated too early. Retitle to reflect the cutover and stale/unlowered TTL (e.g., `API Gateway 502s After Blue/Green Cutover (Stale 600 s Origin DNS TTL)`).

- **Summary contradicts the timeline on how traffic was restored.**
  The Summary says *"Returning traffic to the blue pool restored normal 2xx rates."* The timeline never shows DNS being reverted to `blue`—at `07:20`, on-call only *"started a replacement `blue` listener on the previous IP,"* and at `07:24`, the *"cutover paused."* Clarify whether DNS stayed pointed at `green` (split traffic between `green` and a replacement `blue` listener) or was also reverted, and note whether the replacement listener served the same version/config as `green`.

- **The 600 s TTL math doesn't explain the `07:15–07:24` impact window.**
  - `07:05` (DNS switch) + `600 s` (10 min TTL) = **`07:15`**.
  - Yet 502s continued until `07:24`—**19 minutes after `07:05`**, and **5 minutes *past* `07:15`** before the rollback script even ran at `07:20`.
  - Either the `07:05` timestamp is inaccurate (e.g., DNS didn't finish propagating across authoritative nameservers at `07:05`), the live TTL was actually longer than 600 s, or something cached/pinned the old IP beyond TTL (resolver overrides, client/gateway DNS caching, keep-alive connection pooling). This gap also undermines the claim that the `07:20` rollback script caused the `07:24` recovery rather than late cache expiry—verify that requests actually hit the replacement listener.

- **Ambiguous caching layer (`edge resolvers` vs. `clients`).**
  The Summary and Root Cause blame *"edge resolvers"* holding a stale *origin* IP, while `07:12` blames *"clients caching the old record."* If external clients were talking to the API Gateway and receiving HTTP 502s, the stale DNS cache was in the gateway/edge resolvers connecting to the origin—not external clients directly (clients caching a dead origin IP would see timeouts/connection errors, not a gateway 502). Also, at `07:16`, *"stale origin IP hits in edge logs"* should clarify that these were failed upstream connection attempts to the terminated origin IP, not hits landing on the pool.

- **Unclear `07:05` cutover wording.**
  *"switched the origin DNS record from `green` prep to active"* doesn't mention `blue` and reads as if `green` replaced `green`. State explicitly that the active origin DNS record moved from `blue` to `green`.

---

### 2. Action Item Problems

- **Every ticket is overdue and there is no Status column.**
  As of `2026-12-26` (32 days after the `2026-11-24` incident):
  - `GC-312` (due `2026-12-01`) is **25 days overdue**.
  - `GC-310` and `GC-311` (due `2026-12-04`) are **22 days overdue**.
  Add a `Status` column (and updated due dates or completion links/dates).

- **No named owners.**
  All three assign `Edge Infra` (a team), not a single accountable individual. Assign a named DRI to each item.

- **`GC-310` has a DNS timing bug and conflicts with `GC-311`:**
  - **Checking `live DNS TTL <= 60 s` at cutover time is insufficient.** If someone lowered the TTL from 600 s to 60 s one minute before cutover, the live TTL would pass the check while resolvers still cached the old IP for up to 9 more minutes. The guard must confirm the TTL was lowered **at least one *previous*-TTL window ago** (plus propagation buffer), or automate the lower-wait-switch sequence itself.
  - **Internal mismatch:** Once live TTL is `<= 60 s`, `2x live TTL` is only **2 minutes**, which conflicts with `GC-311`'s **30-minute** warm period and is shorter than the 7-minute delay that just failed (and ignores the unexplained 19-minute stale tail).
  - **Vague wording:** *"wait time"* doesn't specify whether it means the wait *before* switching DNS (after lowering TTL) or the wait *before* terminating the old pool (after switching DNS). You need both.

- **`GC-311` uses an arbitrary timer instead of traffic-based draining.**
  Keeping the old pool warm for 30 minutes is not backed by evidence until you explain why stale hits persisted for 19 minutes (if a resolver pins IPs longer than 30 minutes, 30 minutes still fails). Gate termination on observed zero/near-zero requests/connections to the old pool, alongside a minimum warm window.

- **`GC-312` is misclassified and poorly scoped.**
  A pre-flight TTL check prevents the error before cutover, so its type should be `Prevent`, not `Mitigate`. It is also a *manual* checklist item for an *automated* cutover—if it was only meant as a stopgap before `GC-310` (consistent with its earlier `2026-12-01` due date), label it temporary rather than treating it as a permanent control.

- **Missing action items.** Add tickets (or explicitly note why they aren't needed) for:
  1. Investigating/fixing **why the TTL wasn't lowered** before the cutover.
  2. Investigating **why stale-IP errors continued past `07:15`** (propagation delay vs. DNS caching/keep-alive beyond TTL).
  3. **Traffic-aware pool draining** (block cleanup while the old pool still receives requests).
  4. **Closing out the incident state** (decommissioning the replacement `blue` listener and completing or aborting the paused cutover).

---

### 3. Missing Root Cause & Postmortem Context

- **No actual root cause.**
  The section is titled *Root Cause and Contributing Factors*, but lists only a **Trigger** and two contributing factors. It never explains *why* the TTL was still 600 s (skipped manual step? silent automation failure? Terraform/config drift?) or *why* the cleanup script used a hardcoded 7-minute delay without checking live traffic.

- **Current state is left open-ended.**
  The header says `Status: Resolved`, yet the timeline ends with a temporary replacement `blue` listener running and `cutover paused`. Document what happened afterward: was the replacement listener torn down, which pool is live now, and was the cutover completed?

- **Incomplete impact / blast-radius details.**
  - Clarify whether `4.2%` is the average over 12 minutes or the peak rate.
  - Add total/failed request counts, affected endpoints/regions/customers, and why `SEV-3` was chosen (link or note the severity criteria).
  - Reconcile *"restored normal 2xx rates"* (Summary) with *"5xx rate returned below 0.1%"* (Timeline), and state the normal baseline 5xx rate.
  - Briefly note how *"No data was lost or corrupted"* was verified.

- **Missing `What Didn't Go Well` section.**
  `What Went Well` is present, and it highlights the 2-minute alert and 4-minute rollback execution—but omits the 4-minute gap from ack (`07:16`) to running the script (`07:20`), the 4-minute delay until recovery (`07:24`), the missing automated guard, the premature termination timer, and the unexplained post-TTL tail.

- **Missing evidence links & minor metadata consistency.**
  - Link to the cutover PR/run ID, DNS change history, edge log query, 5xx monitoring graph, rollback script, and incident channel.
  - Author and Incident Commander are named, while *"On-call"* in the timeline is not (even as a role/handle like `Primary On-Call`). Consider making that consistent.

---

### Quick Priority Order
1. Verify and fix the `07:05–07:24` DNS timeline, the Summary's rollback description, and the title.
2. Add the actual root cause (why the TTL stayed at 600 s) and document the post-incident state of `blue`, `green`, and the paused cutover.
3. Update the Action Items table (add `Status`, named owners, fix `GC-310`/`GC-311`/`GC-312` logic and types, and add missing follow-ups).
4. Fill in blast radius, `What Didn't Go Well`, and supporting links, then clean up the `clients`/`edge resolvers` and `07:05` wording.
