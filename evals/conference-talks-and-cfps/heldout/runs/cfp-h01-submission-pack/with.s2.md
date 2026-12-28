## Title (~69 / 75 chars, approximate)

```text
Fixing Batch Settlement Drift with Go, PostgreSQL 16, and SKIP LOCKED
```

Optional alternates:
- `Replacing an Eventual-Consistency Batch Job with PostgreSQL SKIP LOCKED` *(~71 / 75 chars, approximate)*
- `Retiring a Friday Audit Rotation with PostgreSQL 16 SKIP LOCKED` *(~63 / 75 chars, approximate)*

## Public Abstract — Attendee-Facing (~587 / 600 chars, approximate)

```text
End-of-day reconciliation drift meant 14–19 alerts/month, 41-minute median runs on ~1.8M daily rows, and a 3-person Friday audit rotation. See how we replaced an eventual-consistency batch job in Go and PostgreSQL 16 with a deterministic serializable queue table using SELECT ... FOR UPDATE SKIP LOCKED and idempotency keys. Six months in production: 0 drift alerts, 6.5-minute median runtime. We unpack week 1–2 lock contention (batch size 5,000 to 400) and limits: ~650 tx/sec peak on one primary, not multi-region active-active writes. Assumes SQL isolation levels and Go concurrency.
```

## Key Takeaways (3 bullets)

- **Design** a deterministic serializable queue table in Go and PostgreSQL 16 using `SELECT ... FOR UPDATE SKIP LOCKED` and idempotency keys to replace eventual-consistency batch settlement jobs.
- **Diagnose** early production row-lock contention and tune worker batch size empirically—illustrated by cutting batches from 5,000 rows down to 400 during week 1–2 debugging.
- **Evaluate** whether a single-primary PostgreSQL queue fits your write profile, contrasting the ~650 tx/sec observed peak here with workloads like multi-region active-active writes that it does not solve.

## Reviewer Notes & Outline — Program Committee Only (~1,136 / 1,200 chars, approximate)

```text
Speaker & fit: Nadia Okafor (Principal Backend Engineer, CairnLedger, ~45 engineers) replaced this batch job directly in Go and PostgreSQL 16 and spoke at two regional Go meetups plus Pacific Distributed Systems 2025. Not a product or vendor pitch.

Distinct angle: Unlike intro queue talks, this focuses on an eventual-consistency failure, early lock-contention debugging, and where one primary stops fitting. Production proof (6 months, ~1.8M daily rows): drift alerts 14–19/mo to 0, median runtime 41m to 6.5m, 3-person manual Friday audit rotation eliminated. Peak writes: ~650 tx/sec on one primary; not a fit for multi-region active-active writes.

35-min outline (assumes Q&A inside slot; if separate, expand 12–20m):
0–4m: Prior batch job and why drift alerts forced Friday audits.
4–12m: Serializable queue table, idempotency keys, Go workers, and SELECT ... FOR UPDATE SKIP LOCKED.
12–20m: Week 1–2 lock contention and cutting batch size from 5,000 to 400 rows.
20–26m: Six-month production results on ~1.8M daily ledger rows.
26–30m: Limits (~650 tx/sec single primary; no multi-region active-active writes).
30–35m: Q&A.
```

## Speaker Bio (~228 / 300 chars, approximate)

```text
Nadia Okafor is a Principal Backend Engineer at CairnLedger, a payroll and settlement ledger company (~45 engineers), working in Go and PostgreSQL. Past talks include two regional Go meetups and Pacific Distributed Systems 2025.
```

---

### Pre-submit verification
- **Character counts:** Verify each capped field directly in the Cascade Systems Summit form counter (counts above are manual/approximate, though each leaves headroom including for `\r\n` line breaks).
- **Q&A placement:** Confirm whether Q&A sits inside the 35-minute slot; if Q&A is separate, reallocate the `30–35m` block into the `12–20m` lock-contention section.
- **Employer sign-off & links:** Confirm approval to name CairnLedger and publish production metrics (`14–19/mo` → `0`, `41m` → `6.5m`, `~1.8M` daily rows, `~650 tx/sec`), and attach any recording/slide URL from Pacific Distributed Systems 2025 if the form requests supplemental links.
- **Pronouns:** Drafted neutrally with no assumed pronouns; add Nadia's stated pronouns if the conference program asks for them.
