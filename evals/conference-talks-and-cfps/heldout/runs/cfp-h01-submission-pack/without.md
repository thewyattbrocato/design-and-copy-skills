Here is a complete CFP submission for Cascade Systems Summit using only the verified facts provided. All text is plain ASCII (so character counts match UTF-8 bytes), and every field stays inside its hard limit.

### Title (`64 / 75` chars)
```text
Batch to Queue: Deterministic Settlement in Go and PostgreSQL 16
```

### Public Abstract (`583 / 600` chars)
```text
CairnLedger replaced an eventual-consistency batch settlement job in Go + PostgreSQL 16 with a deterministic serializable queue table using SELECT ... FOR UPDATE SKIP LOCKED and idempotency keys. In 6 months in production (~1.8M daily ledger rows), end-of-day reconciliation drift alerts fell from 14-19/mo to 0, median batch runtime dropped from 41 to 6.5 min, and a 3-person manual Friday audit rotation ended. I'll cover the design, week 1-2 lock contention (worker batch size: 5,000 to 400 rows), and limits: ~650 tx/sec peak on one primary, no multi-region active-active writes.
```

### Key Takeaways (exactly 3 bullets)
- **Queue-based settlement design:** How CairnLedger replaced an eventual-consistency batch settlement job in Go and PostgreSQL 16 with a deterministic serializable queue table using `SELECT ... FOR UPDATE SKIP LOCKED` and idempotency keys.
- **Batch sizing and lock contention:** What surfaced during weeks 1-2 in production and why early lock-contention debugging required cutting worker batch size from 5,000 rows down to 400.
- **Single-primary fit and boundaries:** How to weigh the 6-month production results (end-of-day reconciliation drift alerts down from 14-19/month to 0, median batch settlement runtime down from 41 to 6.5 minutes on ~1.8M daily ledger rows, and a 3-person manual Friday audit rotation eliminated) against where this pattern stops working (~650 tx/sec peak write throughput on a single primary PostgreSQL instance; does not solve multi-region active-active writes).

### Reviewer Notes & Outline (`1,083 / 1,200` chars; `1,092` if form uses CRLF)
```text
35-min technical talk for intermediate/advanced backend engineers (Go + PostgreSQL). 6-month production report; no synthetic benchmarks or product pitches.

Outline (35 min):
0-5m: Problem. CairnLedger (~45 eng) eventual-consistency batch settlement job on ~1.8M daily ledger rows: 14-19/mo end-of-day reconciliation drift alerts, 41m median runtime, 3-person manual Friday audit rotation.
5-15m: Design. Replacing the batch job with a deterministic serializable queue table in Go + PostgreSQL 16 using SELECT ... FOR UPDATE SKIP LOCKED and idempotency keys.
15-23m: Week 1-2 debugging. Early lock contention after rollout and why it required cutting worker batch size from 5,000 rows down to 400.
23-30m: Results & limits. After 6 months in production (0 end-of-day drift alerts/mo, 6.5m median batch runtime, manual Friday audit rotation eliminated), explicit limits: ~650 tx/sec peak write throughput on a single primary PostgreSQL instance; no multi-region active-active writes.
30-35m: Q&A.

Prior talks: two regional Go meetups and one talk at Pacific Distributed Systems 2025.
```

### Speaker Bio (`211 / 300` chars)
```text
Nadia Okafor is a Principal Backend Engineer at CairnLedger, a payroll and settlement ledger company (~45 engineers). Prior speaking: two talks at regional Go meetups and one at Pacific Distributed Systems 2025.
```

*Note: One technical point worth double-checking before submitting—if PostgreSQL reviewers ask during Q&A how `SERIALIZABLE` isolation interacts with `SELECT ... FOR UPDATE SKIP LOCKED`, you may want to be ready to clarify your exact transaction isolation settings in the talk, since the notes didn't specify them (nothing unstated was added here). Also note that character counts were verified manually rather than by script, since shell execution is restricted in this environment.*
