Here is a grounded CFP draft for **Switchyard DevConf** (30 minutes) built strictly from your notes, with `[TBD]` markers anywhere details aren't confirmed yet.

---

### Title

**Replacing Redis with Postgres `LISTEN/NOTIFY` (and the Silent Failures in Rollout)**

*Optional alternates:*
- *One Fewer Cluster to Page On: Feature Flags with Postgres `LISTEN/NOTIFY` in Go*
- *Quietly Broken: What Bit Us When We Ripped Redis Out of Our Feature-Flag Service*

---

### Public Abstract

Running a separate Redis cluster to back `Flagstone`, our internal feature-flag evaluator, meant paying for extra infrastructure and keeping another tier in our on-call rotation. So we ripped Redis out and replaced it with PostgreSQL `LISTEN/NOTIFY` feeding an in-memory cache inside each Go service.

Deleting the Redis cluster worked: it saved money and removed an entire cluster our team had to get paged on. But the rollout was rougher than the architecture diagram suggested. PgBouncer in transaction mode silently swallowed `LISTEN`, and quiet reconnect drops left pods holding stale flags without raising an obvious alarm.

In this 30-minute talk, I’ll walk through the before-and-after design, the rollout failures that actually bit us, how we approached staleness and connection handling, and the operational trade-offs that remain. You’ll leave with a practical way to decide when Postgres is enough for feature flags—and what failure modes to test before deleting a cluster of your own.

*(~158 words; works as-is without numbers if FinOps metrics aren't ready in time.)*

---

### 3 Takeaways

1. **Evaluating whether Postgres `LISTEN/NOTIFY` + in-memory Go caching can replace Redis:** When cutting a cluster genuinely lowers cost and on-call load, and what trade-offs stay behind.
2. **Why PgBouncer transaction mode breaks `LISTEN` silently:** What that failure looks like during rollout and what to verify about pooling before shipping.
3. **Catching quiet reconnect drops before pods serve stale flags:** Why dropped listener connections fail silently in production and what to test around reconnection and staleness.

---

### Reviewer Outline / Notes

- **Target audience:** Backend, Go, and platform engineers running Postgres, Redis, or internal feature-flag services.
- **Format / tone:** 30-minute practical experience report covering both the simplification win and the rollout failures—not a victory-lap pitch.
- **Timing breakdown (30 min):**
  - **0–3 min — Why we questioned Redis:** What `Flagstone` does, why maintaining a separate cluster bothered us, and the on-call cost behind the decision.
  - **3–8 min — The new architecture:** PostgreSQL `LISTEN/NOTIFY` pushing updates to an in-memory cache in each Go service.
  - **8–16 min — What broke in rollout:** PgBouncer in transaction mode silently swallowing `LISTEN`, and quiet reconnect drops leaving pods serving stale flags.
  - **16–21 min — Mitigations & walkthrough:** `[TBD: add 1–2 sentences naming the exact fixes/detection you deployed]` plus `[TBD: live demo OR recorded terminal clips]`.
  - **21–25 min — Results & trade-offs:** Deleting the cluster and cutting on-call pages, plus `[TBD: insert before/after p99 latency and monthly AWS savings once confirmed by FinOps, or keep qualitative if still pending]`.
  - **25–30 min — Decision checklist & Q&A:** When Postgres `LISTEN/NOTIFY` is enough vs. when to keep Redis (reserves the final ~3–5 min for Q&A if Q&A is inside the 30-minute slot).
- **Speaker bio:** `[TBD — paste final bio before submitting]`

---

### Pre-Submit Verification Checklist

- [ ] **FinOps & latency metrics:** Add verified monthly AWS savings and before/after p99 latency if they land in time—otherwise keep the abstract qualitative so you aren't guessing.
- [ ] **Exact failure fixes:** Fill in the specific fixes or detection you actually shipped for PgBouncer transaction mode and quiet reconnect drops so reviewers see concrete takeaways.
- [ ] **Public naming clearance:** Confirm it's fine to name `Flagstone` and describe the rollout issues publicly; otherwise swap `Flagstone` for *"our internal feature-flag evaluator"*.
- [ ] **Demo format call:** Decide between a live demo and recorded terminal clips (recorded clips are usually safer for showing PgBouncer/reconnect failures cleanly inside 30 minutes) and update the reviewer notes.
- [ ] **Bio & speaker details:** Write your bio (and prep any required headshot/links).
- [ ] **CFP rules & blind review:** Check Switchyard DevConf's word/character limits, whether Q&A is inside the 30 minutes, and whether reviewer fields are anonymized (strip internal names or employer clues if so).
- [ ] **Final `[TBD]` sweep:** Remove every placeholder marker and verify every remaining claim matches what actually ran in production.
