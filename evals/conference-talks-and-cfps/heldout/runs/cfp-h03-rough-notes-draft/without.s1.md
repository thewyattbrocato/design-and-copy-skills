Here is a ready-to-edit draft for your Switchyard DevConf CFP based strictly on your notes, with bracketed placeholders where details are still open.

---

### Title
**Deleting Redis for Feature Flags: Postgres `LISTEN/NOTIFY` in Production (and What Broke)**

*Quick alternatives if you want a shorter or punchier angle:*
- **We Replaced Redis with Postgres `LISTEN/NOTIFY`. PgBouncer Had Thoughts.**
- **Fewer Clusters, Fewer Pages: Moving Feature Flags Off Redis in Go**

---

### Public Abstract
`Flagstone`—our internal feature-flag evaluator—relied on a dedicated Redis cluster that cost money to run and gave our on-call rotation one more thing to page on. So we ripped it out and replaced it with PostgreSQL `LISTEN/NOTIFY` feeding an in-memory cache inside each Go service.

Deleting the cluster worked—`[optional: cut monthly AWS spend by X% / $Y and shifted p99 evaluation latency from A to B—or delete this clause if FinOps hasn't finalized numbers]`—but the rollout bit us in two quiet, nasty ways. First, PgBouncer in transaction mode silently swallowed `LISTEN` without making the failure obvious. Second, silent reconnect drops left individual pods quietly serving stale flags.

In this 30-minute talk, I'll walk through the architecture swap, the exact failure modes we hit in production, how we fixed them `[confirm: pooling/routing change and reconnect recovery]`, and how to decide whether dropping Redis for Postgres makes sense for your own services.

---

### 3 Takeaways
1. **A concrete checklist for evaluating Redis vs. Postgres `LISTEN/NOTIFY`:** when an in-memory cache plus Postgres notifications can legitimately let you delete a Redis cluster—and what operational overhead disappears with it.
2. **Why PgBouncer in transaction mode breaks `LISTEN/NOTIFY` quietly:** what happens when `LISTEN` goes through transaction pooling, how to spot the silent failure mode early, and what to check before shipping.
3. **How to catch and recover from silent reconnect drops:** designing Go services so a dropped notification stream never leaves pods quietly serving stale feature flags.

---

### Reviewer Outline & Notes (30 minutes)

**Format:** 26 min talk + 4 min Q&A *(demo format TBD: `[live demo / recorded terminal clips]` showing the silent failure behavior)*
**Audience:** Backend, Go, and platform/infra engineers running PostgreSQL and Redis in production.

- **0:00–0:03 (3 min) — Why we picked this fight**
  Context on `Flagstone`, why a dedicated Redis cluster existed, and the cost + on-call paging burden of keeping it alive.
- **0:03–0:09 (6 min) — The replacement architecture**
  Swapping Redis for PostgreSQL `LISTEN/NOTIFY` plus a per-pod in-memory cache in each Go service. What changed in the read/write path and what operational risks we accepted.
- **0:09–0:16 (7 min) — Rollout bite #1: PgBouncer in transaction mode**
  How transaction pooling silently swallowed `LISTEN`, why the failure wasn't loud during rollout, `[demo or clip: reproducing the silent miss]`, and how we changed the setup to stop it `[insert exact fix]`.
- **0:16–0:22 (6 min) — Rollout bite #2: Quiet reconnect drops and stale flags**
  How dropped connections left pods running on stale in-memory state, how we caught it, and the recovery/guardrail pattern we put in place `[insert exact fix]`.
- **0:22–0:26 (4 min) — Outcomes and trade-offs**
  Decommissioning the Redis cluster, on-call impact, `[FinOps monthly AWS cost reduction + p99 latency delta—if cleared to share]`, and when you should *keep* Redis instead.
- **0:26–0:30 (4 min) — Q&A**

**Reviewer Notes *(replace brackets before submitting)*:**
- Speaker bio: `[Insert finalized short bio]`.
- Demo status: deciding between a live demo and recorded terminal clips for the failure-mode walkthrough (will bring recorded clips as a backup if running live).
- Metrics: final p99 latency and monthly AWS savings are pending FinOps sign-off; if approved, they will be included in the slides (if not, the talk still stands on architecture, failure modes, and deleting the cluster).

---

### Pre-Submit Verification Checklist
- [ ] **FinOps & latency numbers:** Add exact p99 latency and monthly AWS cost drop (with baseline and measurement window) if FinOps sends them in time and approves sharing them publicly—otherwise delete the bracketed metrics clause from the abstract and notes.
- [ ] **Speaker bio:** Draft and paste your bio (and check if the form also asks for headshot, title/company, or links).
- [ ] **Demo decision:** Pick live demo vs. recorded terminal clips and update the Reviewer Outline/Notes (and check Switchyard DevConf's A/V/Wi-Fi notes if going live).
- [ ] **Exact remediation details:** Fill in the two `[insert exact fix]` spots in the outline—how you got `LISTEN` past PgBouncer transaction mode, and how you detected/recovered from silent reconnect drops.
- [ ] **Public naming & blind review:** Confirm you're cleared to name `Flagstone` (plus any cost or incident details) publicly. If Switchyard DevConf uses anonymized/blind review, remove internal names and any identifying company details from the title, abstract, and reviewer notes.
- [ ] **Form constraints:** Check whether the 30-minute slot includes Q&A (adjust the 26+4 split if Q&A is separate) and verify word/character limits for each CFP field.
