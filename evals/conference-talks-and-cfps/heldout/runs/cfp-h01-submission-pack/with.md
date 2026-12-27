### Title *(max 75 chars — recommended + 2 alternates)*

Recommended *(~66 / 75 chars)*:
```text
When One PostgreSQL 16 Queue Beats Eventual-Consistency Batch Jobs
```

Alternate — mechanism angle *(~55 / 75 chars)*:
```text
Deterministic Settlement Queues With Go and SKIP LOCKED
```

Alternate — outcome angle *(~61 / 75 chars)*:
```text
Cutting Settlement Drift With Serialized PostgreSQL 16 Queues
```

### Public Abstract *(attendee-facing, ~583 / 600 chars)*

```text
Eventual-consistency batch settlement left our Go and PostgreSQL 16 ledger with 14–19 reconciliation drift alerts/month, 41-min median runs (~1.8M daily rows), and a 3-person manual Friday audit. We moved to a deterministic serializable queue table using SELECT ... FOR UPDATE SKIP LOCKED and idempotency keys. Six months in production: 0 drift alerts, 6.5-min median runtime, and no Friday audit—once lock-contention fixes cut batches from 5,000 to 400 rows. Weigh this design (~650 tx/sec single-primary peak); not multi-region active-active. Prereq: SQL transactions, locking, Go.
```

### Key Takeaways *(exactly 3 bullets)*

- **Design** a deterministic serializable queue table in Go and PostgreSQL 16 using `SELECT ... FOR UPDATE SKIP LOCKED` and idempotency keys to replace eventual-consistency batch settlement jobs.
- **Diagnose** worker lock contention early in rollout, applying the week 1–2 lesson that required cutting batch size from 5,000 rows down to 400.
- **Evaluate** whether a single-primary PostgreSQL queue fits your write profile (illustrated by ~650 tx/sec peak throughput across ~1.8M daily ledger rows) versus workloads requiring multi-region active-active writes.

### Reviewer Notes & Outline *(program committee only, ~1,121 / 1,200 chars)*

```text
Angle & fit: Goes past introductory SKIP LOCKED tutorials into idempotency-keyed settlement, 6 months of production results, and week 1–2 contention tuning. Independent engineering talk—not a product pitch.

Speaker context: Nadia Okafor is a Principal Backend Engineer at CairnLedger (~45 engineers) presenting firsthand migration work; previously gave two regional Go meetup talks and one at Pacific Distributed Systems 2025. Dry run available on request.

Timed outline (35 min, incl. 5 min Q&A; if Q&A is separate, 5 min expands debugging):
0–4m: Failure mode—end-of-day reconciliation drift (14–19/mo), 41m median runs (~1.8M daily rows), 3-person manual Friday audit.
4–12m: Queue design—deterministic serializable transitions, idempotency keys, Go + PostgreSQL 16 workers using SELECT ... FOR UPDATE SKIP LOCKED.
12–20m: Rollout & week 1–2 lock contention—cutting worker batches from 5,000 to 400 rows; 6-month results (0 drift alerts, 6.5m median, audit retired).
20–27m: Limits—single-primary fit at ~650 tx/sec peak; multi-region active-active out of scope.
27–30m: Adoption checklist for backend teams.
30–35m: Q&A.
```

### Speaker Bio *(~238 / 300 chars)*

```text
Nadia Okafor is a Principal Backend Engineer at CairnLedger, a ~45-engineer payroll and settlement ledger company, working in Go and PostgreSQL. Nadia has given two talks at regional Go meetups and one at Pacific Distributed Systems 2025.
```

---

### Pre-submit verification

- **Character counts:** Counts above are close manual counts (including spaces, punctuation, and line breaks), all leaving comfortable headroom under each cap; double-check in the submission form box before submitting, especially for Reviewer Notes if the form counts CRLF line breaks (`+1` char per newline).
- **Q&A placement:** Confirm whether Cascade Systems Summit includes Q&A inside the 35-minute slot or runs it separately, and adjust the outline header line if needed.
- **Dry-run offer & approvals:** Confirm Nadia is comfortable offering a dry run to the committee, and confirm employer sign-off to share CairnLedger's name and production figures publicly.
- **Supplemental links:** No slide, repo, or video URLs were supplied, so none were included; add them only if the form requests them.
