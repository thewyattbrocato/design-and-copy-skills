Here is the CFP submission for Cascade Systems Summit (35-minute technical track), using only the verified facts provided.

### Title (67 / 75 chars)
```text
Replacing Batch Settlement with SKIP LOCKED in Go and PostgreSQL 16
```

### Public Abstract (586 / 600 chars)
```text
At CairnLedger, we replaced an eventual-consistency batch settlement job in Go and PostgreSQL 16 with a deterministic serializable queue table using SELECT ... FOR UPDATE SKIP LOCKED and idempotency keys. After 6 months in production on ~1.8M daily ledger rows, end-of-day reconciliation drift alerts fell from 14-19/month to 0, median runtime dropped from 41 to 6.5 minutes, and a 3-person manual Friday audit rotation ended. We cover week 1-2 lock-contention debugging (batch size cut from 5,000 to 400 rows) and limits: ~650 tx/sec single-primary peak, no multi-region active-active.
```

### Key Takeaways (3 bullets)
- How to replace an eventual-consistency batch settlement job in Go and PostgreSQL 16 with a deterministic serializable queue table using `SELECT ... FOR UPDATE SKIP LOCKED` and idempotency keys.
- What week 1–2 lock-contention debugging required in production—specifically cutting worker batch size from 5,000 rows down to 400.
- Where a single-primary PostgreSQL queue stops working: this design fits write throughput peaking around ~650 tx/sec on a single primary instance and does not solve multi-region active-active writes.

### Reviewer Notes & Outline (1,106 / 1,200 chars LF; 1,118 CRLF)
```text
Fit: Built for intermediate/advanced backend engineers evaluating PostgreSQL queues for correctness-sensitive systems. All numbers come from 6 months in production at CairnLedger (~45 engineers).

Speaker track record: Two talks at regional Go meetups and one talk at Pacific Distributed Systems 2025.

35-minute outline:
- 0-4 min: Baseline. Eventual-consistency Go + PostgreSQL 16 batch settlement (~1.8M daily rows), 41 min median runtime, 14-19 end-of-day drift alerts/mo, 3-person manual Friday audit rotation.
- 4-12 min: Design. Deterministic serializable queue table with SELECT ... FOR UPDATE SKIP LOCKED and idempotency keys.
- 12-20 min: Week 1-2 contention. Early lock-contention debugging and cutting worker batch size from 5,000 rows to 400.
- 20-25 min: 6-month results. 0 end-of-day drift alerts, 6.5 min median runtime, manual Friday audit rotation eliminated.
- 25-30 min: Limits. Why this works at ~650 tx/sec peak on one primary and does not solve multi-region active-active writes.
- 30-35 min: Q&A.

No silver-bullet framing; production trade-offs and boundaries are core to the talk.
```

### Speaker Bio (248 / 300 chars)
```text
Nadia Okafor is a Principal Backend Engineer at CairnLedger, a payroll and settlement ledger company (~45 engineers). Working with Go and PostgreSQL, Nadia has given two talks at regional Go meetups and one talk at Pacific Distributed Systems 2025.
```

---
*Notes:*
- Avoided adding unstated claims, benchmarks, awards, retry/index details, demo/repo promises, or assumed pronouns.
- Character counts were tallied manually (shell command execution was denied in this environment), with margin left below every hard limit; double-check in the CFP form counter before submitting.
- Confirm you want CairnLedger named publicly in the abstract and bio before submitting.
