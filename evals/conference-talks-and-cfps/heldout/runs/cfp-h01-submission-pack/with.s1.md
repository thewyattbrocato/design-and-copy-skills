### Title *(max 75 chars — manual count: ~71 / 75)*

```text
From 14-19 Drift Alerts to 0: Serializable Queues in Go and Postgres 16
```

Alternate angles (both under the 75-char cap):
- Trade-off angle *(~63 / 75 chars)*: `When One Postgres Primary Is Enough: Replacing Batch Settlement`
- Runtime & mechanism angle *(~64 / 75 chars)*: `41 Min to 6.5: Deterministic Settlement via Postgres SKIP LOCKED`

---

### Public Abstract *(attendee-facing, max 600 chars — manual count: ~578 / 600)*

```text
Eventual-consistency batch settlement triggered 14-19 monthly reconciliation drift alerts and a 3-person manual Friday audit rotation. We replaced it in Go and PostgreSQL 16 with a deterministic serializable queue table using SELECT ... FOR UPDATE SKIP LOCKED and idempotency keys. Six months in production (~1.8M daily ledger rows): drift alerts hit 0, median runtime fell from 41 to 6.5 min, and the rotation ended. Covers week 1-2 lock contention (batch 5,000 to 400) and scope: ~650 tx/sec peak on one primary; not multi-region active-active. Assumes Go and SQL row locking.
```

---

### Key Takeaways *(exact count: 3 bullets)*

- Design a deterministic serializable queue table in Go and PostgreSQL 16 using SELECT ... FOR UPDATE SKIP LOCKED and idempotency keys to replace eventual-consistency batch settlement jobs.
- Diagnose early row-lock contention and tune worker batch sizing, grounded in our week 1-2 production cut from 5,000 rows down to 400.
- Decide when a single-primary PostgreSQL queue (peaking around ~650 tx/sec) fits your workload—and spot requirements like multi-region active-active writes that rule it out.

---

### Reviewer Notes & Outline *(program committee only, max 1,200 chars — manual count: ~1,100 / 1,200)*

```text
Why this talk: Unlike generic SKIP LOCKED demos, this is a production migration with 6 months live at CairnLedger (~45 engineers), pairing architecture with week 1-2 lock-contention debugging and explicit limits. No product or vendor pitch; patterns apply to any Go + PostgreSQL backend. Prior talks: Pacific Distributed Systems 2025 and two regional Go meetups.

35-minute outline (includes 5 min Q&A; shifts into extra trade-off depth if Q&A is separate):
0-4m Context: eventual-consistency batch failures (14-19/mo drift alerts, 41-min median, 3-person manual Friday audit rotation).
4-14m Architecture: deterministic serializable queue table in Go + PostgreSQL 16 (SELECT ... FOR UPDATE SKIP LOCKED, idempotency keys) for ~1.8M daily ledger rows.
14-22m Debugging: week 1-2 lock contention and cutting worker batch size from 5,000 rows to 400.
22-27m Production results & limits: 6-month outcomes (0 drift alerts, 6.5-min median, Friday rotation retired); ~650 tx/sec peak on one primary, no multi-region active-active.
27-30m Decision framework: when to adopt or skip this pattern.
30-35m Q&A.
```

---

### Speaker Bio *(max 300 chars — manual count: ~232 / 300)*

```text
Nadia Okafor is a Principal Backend Engineer at CairnLedger, a ~45-engineer payroll and settlement ledger company, working in Go and PostgreSQL 16. Previous talks include Pacific Distributed Systems 2025 and two regional Go meetups.
```

---

### Pre-submit verification
- **Character counts:** Counts above are careful manual counts (including spaces, punctuation, and line breaks for the outline), leaving safety buffer under each limit; confirm each field against the form's live counter before submitting.
- **Q&A placement:** Confirm whether Cascade Systems Summit puts Q&A inside the 35 minutes (as budgeted above) or after it.
- **Disclosure approval:** Confirm CairnLedger sign-off to publish the company name and internal metrics (`~1.8M` daily rows, `~650 tx/sec` peak, drift alert counts, runtime drop, and audit rotation).
