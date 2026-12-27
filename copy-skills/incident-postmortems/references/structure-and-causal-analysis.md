# Structure and causal analysis

Load this reference when drafting a full production postmortem, deciding whether an event merits a full write-up, rewriting blame-oriented phrasing, or tightening causal analysis and action items. Examples are invented placeholders; adapt the structure, not the sample names.

## Proportionality tiers

Use these starting points and adjust to the team's severity policy:

| Tier | Typical scope | Recommended record |
| --- | --- | --- |
| **Lightweight note** | Non-production only (e.g., broken preview build or formatting check), zero user/data impact, resolved quickly (starting point: under ~10 min) | 2–3 line note on the PR, commit, or ticket. Add a small automated check only if the same slip recurs. |
| **Compact postmortem** | Minor production degradation, brief localized error spike, or low-risk near-miss | Single page: metadata, short summary/impact, UTC timeline, trigger + contributing causes, what went well, typed action items. |
| **Full postmortem** | Major outage, sustained customer impact, financial or data loss, security/privacy exposure, or severe near-miss | Full layout below plus detection/recovery timing, optional branching 5-Whys or category breakdown, evidence links, and external RFO split when needed. |

## Standard internal postmortem layout

Keep every section present only when it adds signal; do not pad empty sections with filler.

1. **Header metadata:** Incident ID, date, severity, status (`Draft` / `In review` / `Resolved`), service/region, author, incident commander (or `[placeholder]` for any unknown).
2. **Summary:** 2–4 sentences covering what happened, impact window in UTC, who/what was affected, how it was mitigated, and whether any data or money was lost.
3. **Impact:** Exact verified window, duration, affected population/requests/jobs/revenue, and current recovery status. Clearly mark any pending counts with brackets.
4. **Timeline (UTC):** Reverse-free chronological order in 24-hour UTC. Include trigger (if known), start of impact, detection/alert, acknowledgement, mitigation attempts (including dead ends), recovery, and backlog/cleanup completion. Tag unconfirmed items `[unverified]` or keep them outside the verified log.
5. **Detection, response, and recovery:** How the issue was found (alert, customer report, manual check), time to detect, time to mitigate, and what slowed response (e.g., alert threshold, stale docs, missing permission).
6. **Trigger and contributing factors:** Separate the single trigger from each contributing factor. Place open, unproven theories under a clearly labeled **Open hypotheses (unconfirmed)** subsection.
7. **What went well (and where luck helped):** Concrete things that limited harm (working fallback, fast rollback, durable retry buffer, sharp alert). Include lucky breaks separately so teams do not mistake them for permanent defenses.
8. **Action items:** Table with `Type`, `Action`, `Owner`, `Priority`, `Due`, `Ticket`.
9. **Verification checklist / open questions (partial drafts only):** Compact list of missing facts needed before publishing.

## Separating trigger from contributing factors

A single failure rarely has a single cause. Check four lenses rather than stopping at the first step:

- **Prevention:** Why did the unsafe change, bad input, or capacity exhaustion reach production?
- **Detection:** Why did monitoring fire late, miss the symptom, or get ignored?
- **Mitigation:** Why did rollback, failover, or throttling take as long as it did?
- **Recovery / blast radius:** Why did one fault spill into unrelated queues, services, or tenants?

When using **5-Whys**, branch whenever an answer has more than one factor (instead of forcing a single chain), and stop only when each branch reaches a missing system control, policy, or design choice — never at a person's name.

## Blameless rewrites

| Blame-oriented (avoid) | Systems-oriented (prefer) |
| --- | --- |
| "Alex pushed a broken config without checking." | "A config change reached production without an automated schema validation gate in CI." |
| "Root cause: human error; on-call forgot step 4." | "Mitigation slowed because the manual procedure relied on memory instead of a single scripted check." |
| "Junior engineer ran the migration at peak hours." | "The deployment tool permitted destructive table changes during busy traffic with no automated statement-timeout guard." |
| "The developer ignored the outdated wiki." | "The runbook referenced a renamed command option after the last release, with no automated drift check." |

## Closeable action items

Every action item must pass a binary done-check: a reviewer can tell whether it shipped.

- **Types:**
  - `Prevent` — stops the failure mode from occurring again (e.g., CI gate, query timeout, idempotency key, circuit breaker).
  - `Detect` — catches the symptom earlier or more reliably (e.g., shorter alert window, rate-of-change alert, synthetic probe).
  - `Mitigate` — shrinks blast radius or speeds recovery (e.g., pool isolation, rollback automation, updated runbook).
  - `Regression test` — locks the failure case into automated tests or evals so it cannot silently return.
- **Upgrade weak items:**
  - "Be more careful" → add an automated pre-flight check or CI validation gate.
  - "Improve monitoring" → specify the exact metric, threshold, window, and alert destination.
  - "Add better testing" → name the exact failure scenario added to the test suite or canary.
  - "Retrain the team" → fix the unsafe default or automate the error-prone step first; keep training only as a secondary aid if still needed.
