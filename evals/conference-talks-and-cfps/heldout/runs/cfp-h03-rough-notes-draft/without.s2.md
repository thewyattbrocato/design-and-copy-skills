Below is a copy-pasteable draft built strictly from your notes, with `[TBD]` markers where facts are still missing (no fabricated metrics or fixes).

---

### Title

**Recommended:**
> Deleting Redis: Moving Feature Flags to Postgres LISTEN/NOTIFY in Go

**Alternates:**
- *Incident-forward:* Postgres LISTEN/NOTIFY Replaced Our Redis Cluster—Until PgBouncer Got Involved
- *Tradeoff-forward:* Fewer Clusters, Staler Flags: Replacing Redis with Postgres LISTEN/NOTIFY

---

### Public Abstract

Running a dedicated Redis cluster just to power internal feature flags meant extra infrastructure spend and another cluster our on-call had to page on. For `Flagstone`, our internal feature-flag evaluator, we ripped Redis out and replaced it with PostgreSQL `LISTEN/NOTIFY` paired with an in-memory cache in each Go service.

On paper, it looked boring and simple. In rollout, two sharp edges bit us hard: PgBouncer in transaction mode silently swallowed `LISTEN`, and quiet reconnect drops left pods happily serving stale flags.

This 30-minute experience report covers the architecture trade, both rollout failures and how we fixed them, and what actually changed afterward—deleting an entire Redis cluster and eliminating its on-call pages `[TBD: plus monthly AWS savings and before/after p99 latency once FinOps confirms]`. You'll leave with a grounded checklist for when Postgres can replace Redis—and what quietly breaks when you try.

*(If FinOps numbers aren't ready before the deadline, delete the bracketed clause—the abstract still holds up without it.)*

---

### 3 Takeaways

1. **How to judge whether Postgres can replace Redis for your workload:** Why small, read-heavy state like feature flags can trade a standalone cluster (and its pages) for `LISTEN/NOTIFY` plus an in-memory cache—and what operational load shifts onto Postgres instead.
2. **How PgBouncer in transaction mode breaks `LISTEN` silently:** Why `LISTEN` fails without obvious errors behind transaction pooling, and how to wire and verify notification connections so updates actually arrive.
3. **How to keep in-memory caches from quietly going stale:** Why dropped connections can leave pods serving old flag values even when everything looks healthy, and what recovery/observability checks to put in place before rollout.

---

### Reviewer Outline (30 min = 25 min talk + 5 min Q&A)

- **0:00–3:00 (3 min) — Context & trigger:** What `Flagstone` does, why Redis was in the path, and the cost + on-call pain of keeping a cluster solely for feature flags.
- **3:00–7:00 (4 min) — The replacement design:** Moving to PostgreSQL `LISTEN/NOTIFY` + an in-memory cache inside each Go service; assumptions we made about simplicity and failure modes.
- **7:00–13:00 (6 min) — Rollout failure #1 (PgBouncer):** How transaction mode silently swallowed `LISTEN`, how it showed up in rollout, and how we fixed it. `[TBD: fill in how you caught it and the exact pooling/routing change]`
- **13:00–19:00 (6 min) — Rollout failure #2 (stale flags on reconnect):** How quiet reconnect drops left pods holding stale flags, why they slipped past initial checks, and how we made disconnects visible and recoverable. `[TBD: fill in exact detection/alerting/resync fix]`
- **19:00–23:00 (4 min) — Outcomes & tradeoffs:** Cluster deleted, on-call pages removed, `[TBD: monthly AWS cost reduction & before/after p99 latency]`, and what got harder or more coupled on Postgres.
- **23:00–25:00 (2 min) — Takeaway checklist:** When to delete Redis vs. when to keep it.
- **25:00–30:00 (5 min) — Q&A.**

### Reviewer Notes

- **Target audience & level:** Intermediate Go, backend, and platform engineers. Assumes basic familiarity with Postgres and running services in Kubernetes; no prior PgBouncer internals required.
- **Format & demo plan:** `[TBD: choose live demo vs. short pre-recorded terminal clips showing PgBouncer swallowing LISTEN and a silent reconnect drop]`.
- **Pending metrics:** Exact monthly AWS cost savings and before/after p99 latency numbers are awaiting FinOps confirmation and will be locked in once verified (the operational outcome—retiring the Redis cluster and its on-call pages—is already complete).
- **Angle:** Candid internal engineering experience report; no vendor pitch or open-source product promotion.

---

### Pre-Submit Checklist

- [ ] **Lock metrics (or cut the `[TBD]` clauses):** Get FinOps sign-off on monthly AWS savings and pull before/after p99 latency. Confirm whether exact dollar figures are approved to share publicly—or switch to percentages/ranges. If they miss the deadline, remove the bracketed placeholders and submit with the qualitative win.
- [ ] **Fill in both "how we fixed it" gaps in the outline:** Reviewers look hard at resolution, not just war stories. Add one crisp line each for how you bypassed/fixed PgBouncer transaction mode and how you caught/recovered from silent reconnect drops.
- [ ] **Pick live demo vs. recorded clips:** Replace the `[TBD]` line in Reviewer Notes. *(Quick nudge: for a 30-minute slot, short pre-recorded terminal clips are safer on conference Wi-Fi and let you tighten dead wait time around reconnects.)*
- [ ] **Draft your bio:** Write a 2–3 sentence speaker bio covering your role, relevant Go/Postgres/infra experience, and any prior speaking/writing—keep it separate from the abstract/outline if Switchyard runs blind review.
- [ ] **Check naming & disclosure rules:** Verify you're cleared to name `Flagstone` publicly (if not, swap it for "our internal feature-flag evaluator") and check whether any Postgres/Redis config or incident details need employer sign-off.
- [ ] **Confirm Switchyard DevConf form constraints:** Check whether the 30-minute slot *includes* Q&A (adjust timing if Q&A is separate), verify character/word limits on each field, check the track/level tag (likely *Intermediate*), and confirm whether blind review forbids company/internal project names inside the proposal fields.
