Submit **Option B** (`Why Our CDC Pipeline Dropped 0.4% of Updates—And the Outbox Pattern That Caught It`).

### Why the program committee will prefer Option B

- **Specificity and originality vs. generic framing:** Option A's title (`"Building Bulletproof Data Pipelines for the AI Era"`) and opening (`"Data quality is the foundation of every reliable analytics and ML product"`) could describe ten other submissions on the same CFP sheet. It also promises `"the AI Era"` and mentions `"ML product"` once without connecting either to the warehouse work. Option B opens with a concrete failure (`"0.4% revenue mismatch at quarter-end"`), names the exact stack and mechanics, and tells reviewers immediately why this session stands apart from general reliability talks.
- **40-minute scope fit:** Option A packs four broad topics—`"schema evolution, orchestration, data contracts, and team ownership"`—across an `"18 months"` modernization into 40 minutes, which signals shallow coverage or pacing trouble. Option B holds one tight arc (silent assumption → two root causes → two mitigations) that fits cleanly inside a single 40-minute slot.
- **Intermediate audience match:** Data and analytics engineers already know silent failures and stale tables hurt; Option A reads like an introductory survey of `"hard-won lessons"` aimed at `"reactive firefighting to proactive reliability"`. Option B goes straight into intermediate mechanics—`"TOASTed PostgreSQL columns omitted from unchanged-row updates"` and `"consumer offset commits racing ahead of dead-letter retries"`—that practicing engineers actually hit.
- **Credible, transferable evidence:** Option B proves the talk exists and comes from real debugging rather than abstract advice, without turning into a vendor pitch. It questions its own assumption (`"Debezium plus Kafka Connect guaranteed zero lost rows"`) honestly and centers on patterns—a transactional outbox and row-hash reconciliation—that transfer beyond one tool.

### Two targeted tweaks to Option B before submitting

Even as the clear winner, Option B has one small inaccuracy in its title and reads slightly like a team war story rather than an attendee promise. Fix just those two points:

1. **Fix the title verb so it matches what actually caught the gap.**  
   As written, `"And the Outbox Pattern That Caught It"` blurs detection and prevention: Finance flagged the mismatch, tracing exposed the causes, the outbox replaced direct CDC for critical billing events, and the row-hash reconciliation check is what detects drift. CDC-savvy reviewers will notice that mismatch immediately.
   - **Suggested title:** `Why Our CDC Pipeline Dropped 0.4% of Updates—And How an Outbox and Row-Hash Check Closed the Gap`

2. **Close the abstract with one verb-first takeaway sentence.**  
   Right now the final sentence stops at `"I'll walk through how we..."`, which tells reviewers what you did but not what attendees leave able to do. Add a single sentence focused on transferable skills and the decision boundary:
   - **Suggested closing line:** `You'll leave able to diagnose TOAST omissions and offset-commit races in an existing CDC pipeline, decide when a transactional outbox fits critical tables, and structure a row-hash reconciliation check.`

---

### Pre-submit checks

- **Back up the latency claim:** Option B ends with `"kept query latency flat under peak load"`. Be ready to support that with real production context or measurements in your reviewer-only notes and slides—or soften it if it reflects only qualitative observation rather than measured load.
- **Account for the second failure mode:** The abstract names `"consumer offset commits racing ahead of dead-letter retries"`, but only explicitly names the source-side outbox and reconciliation check as fixes. Make sure your talk outline covers how you closed that consumer-side race too (and if Kestrel has a separate prerequisites field, note familiarity with PostgreSQL/WAL-based CDC and Kafka Connect offsets there).
