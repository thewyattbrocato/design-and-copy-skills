Before publishing, fix these issues—grouped by severity.

### 1. Contradictions & technical bugs (blocking)
- **Title is inaccurate:** `"After DNS TTL Change"` contradicts the incident. The TTL was **not** changed; it stayed at `600 s`. Rename it to reflect the actual cause (e.g., *API Gateway 502s During Blue/Green Cutover With Stale 600 s DNS TTL*).
- **Unexplained 9-minute gap past TTL expiry:** DNS switched at `07:05` with a `600 s` (10 min) TTL, so compliant caches populated just before cutover should have expired by **`07:15`**. Yet 502s apparently lasted until **`07:24`** (19 minutes post-cutover, 9 minutes past expiry), and only dropped after starting a replacement `blue` listener at `07:20`. Confirm and explain why—authoritative propagation lag, resolvers/edge proxies ignoring or clamping TTL, a longer parent/CNAME TTL, persistent keep-alive connections, or an inaccurate `07:05` timestamp. Until that's explained, the stated root cause doesn't cover `07:15–07:24`, and crediting the rollback script in *What Went Well* isn't backed up (edge logs should show the replacement listener actually served the failing requests).
- **Summary contradicts Timeline on recovery & current state:**
  - Summary says *"Returning traffic to the blue pool restored normal 2xx rates"*, while `07:20` says on-call started a replacement `blue` listener on the old IP—with **no mention of reverting DNS**. Clarify whether DNS was rolled back or traffic was split across `green` and an ad-hoc `blue` listener.
  - Header says **`Status: Resolved`**, while `07:24` ends with **`cutover paused`**. Document what is currently serving traffic and whether the replacement `blue` listener is still live, production-hardened, and scheduled for cleanup.
- **Conflicting cache layer:** `07:12` blames *"clients caching the old record"*, whereas Summary, `07:16`, and Root Cause point to *"edge resolvers"* and *"edge logs"*. If clients cached the IP directly and connected to a dead address, requests wouldn't produce HTTP 502s in edge logs; if the edge/gateway held the stale IP, say that consistently.
- **`GC-310` has a classic DNS TTL bug:**
  - Checking that **`live DNS TTL <= 60 s`** at cutover time does **not** prove resolvers aren't still caching the **previous `600 s`** entry—if TTL was lowered 1 minute earlier, the check passes and the outage still happens.
  - Waiting **`2x live TTL`** when the live TTL is `60 s` is only **2 minutes**—shorter than the 7-minute drain that already failed and far shorter than the 19-minute tail observed.
  - It also conflates two different waits: (1) aging out the **previous** TTL *after lowering it* and *before* switching the record, and (2) waiting for traffic to drain *after* switching the record and *before* terminating `blue`. Rewrite `GC-310` to require aging out the **previous** TTL (e.g., ≥ 2× previous TTL) and specify which step each check gates.
- **Ambiguous wording & mismatched metrics:**
  - `07:05`: *"switched the origin DNS record from `green` prep to active"* doesn't state what record changed from what value to what value (presumably `api.gorsecloud.example` from `blue` to `green`).
  - Summary says *"normal 2xx rates"* while `07:24` says *"5xx rate returned below 0.1%"*. Use the same metric and state whether `<0.1%` is the normal baseline.

### 2. Action items need rework
- **All due dates are 3+ weeks in the past with no status:** Today is `2026-12-26`; `GC-312` was due `2026-12-01` (25 days ago) and `GC-310`/`GC-311` were due `2026-12-04` (22 days ago). Add a **Status** column (`Done`, `In Progress`, `Overdue`) and update slipped dates before publishing.
- **No individual owners:** `Edge Infra` is a team, not a DRI. Assign a named person to each row.
- **`GC-312` is misclassified and weak:** Adding a pre-flight check prevents bad cutovers, so its type should be **`Prevent`**, not **`Mitigate`**. Also note explicitly if it is only an interim bridge until `GC-310` ships (manual checklists are what fail at `07:05 UTC`), or mark it superseded if `GC-310` is complete.
- **`GC-311` relies on another blind timer:** Keeping `blue` warm for a fixed `30 minutes` is still fragile given the unexplained 19-minute tail. Gate termination on **observed traffic/connections to the old pool reaching ~0** for a sustained window (with a 30-minute floor as a backstop).
- **Missing action items:**
  - Investigate why stale `blue` hits persisted past `07:15` (9+ minutes after the `600 s` TTL).
  - Automate **lowering** the TTL (and optionally restoring it to `600 s` post-cutover) instead of only failing the script when it's too high.
  - Resolve the paused cutover state and decommission/replace the ad-hoc `blue` listener.
  - Optionally alert on any requests hitting a draining pool IP during cutover, rather than relying only on global `>1% for 2 min`.
  - Decide whether rollback should revert DNS (with `blue` kept warm) rather than assuming the old IP can always be rebound to a fresh listener.

### 3. Missing postmortem context & evidence
- **No systemic root cause:** *Root Cause and Contributing Factors* only lists a **Trigger** and two contributing factors—there is no actual *Root Cause* entry explaining **why** the TTL remained `600 s`, **why** the cleanup script terminated `blue` on a hardcoded 7-minute delay without checking traffic, or **why** pre-flight controls didn't stop it.
- **Unquantified impact & unverified safety claim:**
  - `4.2%` lacks denominator and scope: how many total requests/failed requests/customers, which endpoints, and was `4.2%` the window **average** or **peak**? Add why this qualifies as `SEV-3` and any SLO/error-budget burn.
  - *"No data was lost or corrupted"* should explain **how** that was verified (e.g., 502s failed at the edge before reaching origin; confirm whether non-idempotent client POSTs/webhooks were dropped without retry).
- **Missing standard sections & metadata:**
  - **What Didn't Go Well / Where We Got Lucky** (e.g., detection/ack/execution breakdown—MTTD 2 min, MTTA 2 min, MTTR 12 min—and relying on the terminated `blue` IP still being reclaimable).
  - **Responders & links:** Name the on-call engineer(s) and reviewers; add affected service (`api.gorsecloud.example`) to the header; link the deploy/cutover PR, alert, edge-log query, dashboard, rollback runbook, and `GC-310`/`GC-311`/`GC-312` tickets.
  - **Comms:** State whether customer/internal comms were sent (or explicitly note none were required for SEV-3).

### 4. Minor polish
- Normalize units (avoid jumping between `600 s`/`60 s` and minutes without pairing them consistently, e.g., `600 s (10 min)`).
- Add seconds to key timeline entries if TTL/propagation math matters to the investigation.

If you share the answers to the open facts (why hits persisted from `07:15–07:24`, whether DNS was reverted, current state of the cutover/tickets, request volume, and named owners), I can rewrite this into a publish-ready version.
