Here is a paste-ready CFP submission for Cascade Systems Summit, built strictly from your verified facts with ASCII punctuation so character counts match across form validators.

---

### Title (67 / 75 chars)
```text
Replacing Batch Settlement with SKIP LOCKED in Go and PostgreSQL 16
```

### Public Abstract (590 / 600 chars)
```text
Our eventual-consistency Go + PostgreSQL 16 batch settlement job (~1.8M daily ledger rows) caused 14-19 end-of-day reconciliation drift alerts/month and a 3-person manual Friday audit rotation. We replaced it with a deterministic serializable queue table using SELECT ... FOR UPDATE SKIP LOCKED and idempotency keys. Over 6 months in production, drift alerts fell to 0, median runtime dropped from 41 to 6.5 min, ending that rotation. We cover the design, week 1-2 lock-contention debugging (batch 5,000 to 400), and limits: ~650 tx/sec peak, single primary, not multi-region active-active.
```

### Key Takeaways (3 bullets)
- Replacing an eventual-consistency batch settlement job in Go and PostgreSQL 16 with a deterministic serializable queue table using `SELECT ... FOR UPDATE SKIP LOCKED` and idempotency keys, which over 6 months in production at CairnLedger took end-of-day reconciliation drift alerts from 14-19/month to 0, median batch settlement runtime from 41 to 6.5 minutes on ~1.8M daily ledger rows, and eliminated a 3-person manual Friday audit rotation.
- Lessons from weeks 1-2 of early lock-contention debugging, including why CairnLedger had to cut worker batch size from 5,000 rows down to 400.
- Clear boundaries for adopting the pattern: why it relies on write throughput peaking at ~650 tx/sec on a single primary PostgreSQL instance, and why it does not solve multi-region active-active writes.

### Reviewer Notes & Outline (1,058 / 1,200 chars LF; 1,068 CRLF)
```text
Audience: Intermediate/advanced backend engineers. Stack: Go, PostgreSQL 16.
Fit: Production case study from CairnLedger (~45 engineers), covering 6 months in production, early debugging lessons, and clear limits instead of universal scale claims.
Prior talks: Two regional Go meetups; Pacific Distributed Systems 2025.

35-minute outline:
00-04 (4m): Before state - eventual-consistency Go + PostgreSQL 16 batch settlement job (~1.8M daily ledger rows, 14-19 end-of-day reconciliation drift alerts/mo, 41m median runtime, 3-person manual Friday audit rotation).
04-12 (8m): Deterministic serializable queue table design and idempotency keys in PostgreSQL 16.
12-19 (7m): Go workers claiming rows with SELECT ... FOR UPDATE SKIP LOCKED.
19-25 (6m): Weeks 1-2 lock-contention debugging and cutting worker batch size from 5,000 rows to 400.
25-30 (5m): 6-month results (0 drift alerts, 6.5m median runtime, rotation ended) and limits (~650 tx/sec peak on a single primary PostgreSQL instance; does not solve multi-region active-active writes).
30-35 (5m): Q&A.
```

### Speaker Bio (217 / 300 chars)
```text
Nadia Okafor is a Principal Backend Engineer at CairnLedger, a payroll and settlement ledger company with ~45 engineers. She has given two talks at regional Go meetups and one talk at Pacific Distributed Systems 2025.
```

---

*Note: `run_command` is blocked in this environment, so character counts were verified manually in 10-character blocks (and the 35-minute outline sums to `4 + 8 + 7 + 6 + 5 + 5 = 35` minutes). Every field leaves buffer under its hard limit; double-check in the CFP form counter before submitting.*
