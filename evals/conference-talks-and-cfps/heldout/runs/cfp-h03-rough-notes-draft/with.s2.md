### Title Options

1. **Deleting Redis for Feature Flags: What Broke When We Moved to PostgreSQL `LISTEN/NOTIFY`** *(recommended)*
2. **After Removing Redis: Two Silent Failures of PostgreSQL `LISTEN/NOTIFY` in Go**
3. **Trading a Redis Cluster for PostgreSQL `LISTEN/NOTIFY`: Feature Flags Without the Extra Pager**

---

### Public Abstract

Maintaining a dedicated Redis cluster for feature flags meant paying for extra infrastructure and giving on-call another system to page on. To simplify our stack, we ripped Redis out of Flagstone—our internal feature-flag evaluator—and replaced it with PostgreSQL `LISTEN/NOTIFY` plus an in-memory cache inside each Go service.

Removing the cluster simplified operations, but the rollout bit us hard with two quiet failure modes: PgBouncer in transaction mode silently swallowing `LISTEN`, and reconnect drops leaving pods holding stale flags.

In this session, we break down the architecture trade-offs behind replacing Redis with Postgres notifications, unpack what caused both silent failures, and share a clear filter for when this trade-off pays off versus when you should keep Redis. Built for backend and platform engineers familiar with Go services, PostgreSQL basics, and connection pooling; prior feature-flag implementation experience is not required.

---

### Key Takeaways

1. **Diagnose** why PgBouncer in transaction mode silently drops `LISTEN` subscriptions and verify connection-pooling paths before rollout.
2. **Design** reconnect and cache-staleness checks so dropped database listeners do not leave Go services silently serving outdated flags.
3. **Evaluate** whether replacing a dedicated Redis cluster with PostgreSQL `LISTEN/NOTIFY` plus an in-memory cache fits your fan-out, freshness, and on-call constraints—and recognize when keeping Redis is the better choice.

---

### Reviewer-Only Outline & Notes

**Timed Outline (30 minutes total: 25 min talk + 5 min Q&A inside the slot)**

- **0:00–3:00 (3 min) — Why the Redis cluster had to justify itself:** Context on `Flagstone`, the operational cost of keeping a separate Redis cluster on call strictly for feature-flag evaluation, and what this talk intentionally leaves out (this is not a "replace Redis everywhere" pitch).
- **3:00–8:00 (5 min) — Architecture swap and boundaries:** Moving to PostgreSQL `LISTEN/NOTIFY` feeding an in-memory cache in each Go service; why feature flags can be a candidate for this pattern, and where the pattern breaks down (high write fan-out, strict freshness guarantees, payload limits).
- **8:00–14:00 (6 min) — Rollout failure 1: PgBouncer in transaction mode:** Why transaction-mode pooling silently swallows `LISTEN` without crashing the process, why it slipped into rollout, and what session-level connection assumptions attendees must check first.
- **14:00–20:00 (6 min) — Rollout failure 2: Quiet reconnect drops and stale flags:** How dropped connections left pods serving stale in-memory flags without obvious errors, and how to compare reconnect/re-sync approaches and staleness guardrails.
- **20:00–23:00 (3 min) — Short walkthrough / demo:** Compact reproduction of silent `LISTEN` loss and stale-flag drift *(format TBD: live terminal demo or recorded terminal clips)*.
- **23:00–25:00 (2 min) — Operational outcome and decision rubric:** Retiring the Redis cluster from infrastructure and on-call paging, verified latency/cost results once finalized, and a short checklist for when *not* to copy this migration.
- **25:00–30:00 (5 min) — Q&A** *(if Q&A sits outside the 30-minute slot, these 5 minutes will expand the failure-mode walkthrough and trade-off comparison).*

**Notes to Organizers**

- **What makes this distinct:** Most "just use Postgres" talks stop at the happy-path architecture diagram. This session centers the two silent rollout failures we actually hit—PgBouncer transaction mode and quiet reconnect drops—alongside clear boundaries for when to keep Redis.
- **Ownership & evidence:** Grounded directly in removing Redis from `Flagstone`, our internal feature-flag evaluator, and deleting the cluster our on-call team had to page on. Final quantitative results are still pending verification: `[insert verified before/after p99 latency and monthly AWS cost drop from FinOps—or remove numeric claims if unavailable]`.
- **Demo risk & format:** Still deciding between a live terminal demo and recorded terminal clips for the 3-minute walkthrough; will lock in the choice before submission (recorded clips are ready as the low-risk fallback).
- **No vendor pitch:** Experience report on general PostgreSQL, pooling, and Go service trade-offs; no product or vendor is being promoted.

---

### Pre-Submit Verification Checklist

- **Pull final metrics:** Confirm before/after p99 latency and monthly AWS cost drop from FinOps (with baseline and timeframe), then paste them into the reviewer notes—or drop any promise of hard numbers if they are not ready.
- **Confirm shipped mitigations:** Verify the exact fixes you implemented for PgBouncer routing and reconnect/staleness recovery so you can add a concrete line on each to the reviewer outline (no specific mitigation was assumed here).
- **Decide demo format:** Choose live demo or recorded terminal clips and update the 3-minute block in the reviewer notes.
- **Write your bio:** Draft your speaker bio separately before submitting (omitted here since it is not finalized yet); lead with your hands-on role and direct ownership of the `Flagstone` migration.
- **Check Switchyard DevConf form rules:** Confirm exact character/word caps for every field, track and audience-level labels, whether Q&A is inside the 30-minute slot, and whether blind review requires removing `Flagstone` or company-identifying details.
- **Verify disclosure approval:** Confirm sign-off to publicly name `Flagstone`, share rollout details, and publish any AWS cost savings.
