### Title Options

1. **When PgBouncer Eats Your `LISTEN`: Replacing Redis with PostgreSQL for Feature Flags** *(Recommended — leads with the sharpest rollout failure and names the trade-off immediately.)*
2. **One Less Cluster to Page On: Moving Feature Flags from Redis to Postgres `LISTEN/NOTIFY`**
3. **Postgres `LISTEN/NOTIFY` Is Not Redis: Rollout Failures from Dropping a Flag Cache Cluster**

---

### Public Abstract

Keeping a Redis cluster alive for an internal feature-flag evaluator means paying for another stateful system—and keeping one more cluster in the on-call rotation. We removed Redis from `Flagstone`, our internal feature-flag evaluator, and replaced it with PostgreSQL `LISTEN/NOTIFY` feeding an in-memory cache in each Go service. We saved money and deleted an entire cluster our on-call used to page on.

The cutover looked straightforward until rollout hit two quiet failures. PgBouncer in transaction mode silently swallowed `LISTEN`, and quiet reconnect drops left pods holding stale flag values without loudly crashing. Neither problem announced itself cleanly—just missed updates and outdated flags.

This session walks through the before-and-after architecture, why transaction pooling and silent disconnects break naive `LISTEN/NOTIFY` listeners, how to guard against stale in-memory state, and when keeping Redis is still the right call. Built for backend and platform engineers running Go services on PostgreSQL who are comfortable with relational SQL and connection pooling; no feature-flag-engine background required.

---

### 3 Takeaways

1. **Diagnose** why PgBouncer in transaction mode silently drops PostgreSQL `LISTEN/NOTIFY` traffic and verify whether your connection path preserves session-scoped subscriptions before cutting over.
2. **Design** reconnect handling and staleness checks around per-pod in-memory caches in Go services so quiet database disconnects surface quickly instead of leaving pods on outdated flags.
3. **Evaluate** when replacing Redis with PostgreSQL `LISTEN/NOTIFY` genuinely removes cost and on-call burden—and when a dedicated cluster is still worth operating.

---

### Reviewer-Only: Timed Outline (30 min total, assuming 5 min Q&A inside slot)

- **0:00–3:00 (3 min) — Why remove Redis from `Flagstone`:** Context on the internal feature-flag evaluator, the cost and on-call burden of keeping a separate Redis cluster, and the constraints for replacing it.
- **3:00–8:00 (5 min) — The new shape (Postgres `LISTEN/NOTIFY` + Go in-memory cache):** How flag updates move from PostgreSQL to each Go pod's local cache, and the operational payoff of retiring the cluster. `[Insert before/after p99 latency and monthly AWS savings once FinOps confirms, or keep qualitative.]`
- **8:00–14:00 (6 min) — Rollout failure #1: PgBouncer in transaction mode:** Why transaction pooling silently swallows `LISTEN`, why the failure stayed quiet during rollout, and `[insert the exact routing/config change shipped to fix it]`.
- **14:00–20:00 (6 min) — Rollout failure #2: Quiet reconnect drops and stale pods:** How dropped listeners left pods serving stale flags without crashing, how it was caught, and `[insert the exact reconnect/resync/alerting mechanism shipped]`.
- **20:00–23:00 (3 min) — Failure reproduction (`[recorded terminal clips / live demo]`):** Short walkthrough reproducing the silent `LISTEN` swallow and/or stale-pod disconnect.
- **23:00–25:00 (2 min) — Decision boundaries:** A practical checklist for deciding whether removing Redis beats keeping it.
- **25:00–30:00 (5 min) — Q&A** *(confirm whether Switchyard DevConf places Q&A inside the 30 minutes)*.

### Reviewer-Only: Notes to Organizers

- **Why this stands apart:** Most `LISTEN/NOTIFY` talks stop at a happy-path tutorial on a single direct connection. This talk centers on two quiet, real rollout failures—PgBouncer transaction mode swallowing `LISTEN` and silent reconnect drops leaving stale in-memory state in Go pods—plus the concrete operational trade-offs of retiring a paged cluster. It is not a vendor or product pitch; every lesson applies across standard Go, PostgreSQL, and connection-pooler setups.
- **Evidence & missing numbers:** Built directly from work replacing Redis in `Flagstone`. Exact p99 latency and monthly AWS cost drop are waiting on FinOps verification and were intentionally kept out of the public abstract rather than estimated.
- **Demo risk plan:** Format is being finalized between recorded terminal clips and a live demo for the 3-minute reproduction block. Recorded clips are the lowest-risk option against venue Wi-Fi or pooler hiccups (and will serve as an immediate fallback if run live).
- **Speaker context:** `[Add 1–2 lines confirming direct ownership of the Flagstone cutover, plus any internal team walkthroughs. If this is a first external conference talk, briefly offer a fuller outline or short dry run to de-risk selection.]`

---

### Pre-Submit Verification Checklist

- **Pull or drop metrics:** Add exact before/after p99 latency and monthly AWS cost drop once FinOps confirms; if they miss the deadline, remove the bracketed metric placeholder from the outline and leave claims qualitative.
- **Fill in actual fixes:** Replace the two bracketed fix placeholders in the reviewer outline with the exact PgBouncer routing change and reconnect/staleness safeguard you shipped—do not generalize beyond what ran.
- **Verify scope and clearance:** Confirm the Redis cluster deletion is complete in production (not partial/staging), verify your ownership wording, and check employer approval to name `Flagstone` and reference AWS savings publicly.
- **Decide demo format:** Pick recorded terminal clips (recommended for a 3-minute repro) or live demo with recorded clips as fallback, then update that line in both the outline and organizer notes.
- **Write your speaker bio:** Keep the public bio short and confident, leading with hands-on Go/PostgreSQL/`Flagstone` work; save any first-time external speaker context strictly for the reviewer-only note (without listing absent repos, papers, or past conferences).
- **Check Switchyard DevConf form rules:** Verify exact character/word caps inside the submission boxes (no caps were provided here), select the matching track and audience level, and confirm whether the 5-minute Q&A sits inside the 30-minute slot—if Q&A is separate, expand the two rollout-failure blocks instead.
