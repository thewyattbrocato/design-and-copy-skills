---
name: incident-postmortems
description: >-
  Use whenever you write, review, split or right-size an engineering or AI-agent incident postmortem, root-cause
  analysis (RCA), or external Reason for Outage (RFO), in any language and at any length - "document why the API went
  down", "write up this outage for the team", "our draft blames an engineer", "separate internal findings from what we
  send clients", "our AI assistant went off the rails", "is this small break worth a full write-up". Covers blameless
  systems framing, UTC timelines separating evidence from hypotheses, multi-factor causes, AI-agent layer isolation and
  regression evals, closeable typed action items, and redacting internal details from external summaries. Not for short
  customer-facing outage apologies or status-page alerts (ux-microcopy), operator runbooks or reference docs
  (technical-documentation), pause or undo controls for autonomous agents (agent-interface-design), or general prose
  trimming (editing-and-cutting).
---

# Incident postmortems

An incident postmortem turns a failure into a durable system improvement. The default failures are blaming an individual, collapsing a multi-factor failure into one line ("human error" or "the model hallucinated"), inventing missing timestamps or revenue losses, writing action items that cannot be closed ("be more careful"), leaking internal infrastructure or other customers' data into external summaries, and writing a heavy report for a trivial break. Keep every claim tied to evidence, aim fixes at systems rather than people, and leave working drafts alone.

## Do not produce

- Personal blame, seniority labels used to assign fault, or "human error" as a stopping-point root cause.
- An invented timestamp, duration, outage window, affected-user count, percentage, revenue loss, SLA credit, severity level, owner, model snapshot, prompt line, or retrieval log entry not present in the supplied notes.
- Mixed or unlabelled time zones inside a timeline without normalizing to UTC or flagging the unverified zone.
- Vague, uncloseable action items ("be more careful", "remind the team", "re-read docs", "add training", "improve monitoring", or "add better testing" without a concrete deliverable and threshold).
- Internal hostnames, private IPs, cloud account IDs, IAM role or policy ARNs, secret prefixes, raw SQL or stack traces, service account names, internal chat/ticket references, other customers' identities or PII, or exploitable steps inside an external or customer-facing summary.
- An absolute guarantee that a failure can never recur, or a claim that one passing replay proves an AI-agent fix works.
- A full multi-section postmortem for a brief, zero-impact non-production slip, or a full rewrite of an already sound draft.

## When not to use

- Short customer-facing outage notices, live status-page banners, or apology emails: `ux-microcopy` (especially its apology and repair reference).
- Operator runbooks, recovery procedures, READMEs, or API reference docs: `technical-documentation`.
- Designing standing permissions, pause, override, or undo controls for autonomous agents: `agent-interface-design` (or `ai-interaction-design` for interactive copilot UI).
- General line editing or tightening of non-incident prose: `editing-and-cutting`.
- Live incident triage or diagnosing currently failing infrastructure: this skill writes and reviews the post-incident record once evidence is being gathered.

An organization's required incident template or legal/regulatory disclosure wording wins over formatting defaults here, except over honesty and safety: never fabricate facts, assign personal blame as root cause, or leak private data externally.

## Right-size before drafting

Match the weight of the document to the actual or potential impact:

- **Default to a full postmortem** when an incident affects customers or production reliability, causes financial or data loss, exposes security/privacy risk, or is a high-severity near-miss.
- **Change when** a failure stayed inside non-production (such as a single preview build or formatting check), caused zero user or data impact, and cleared in a few minutes (starting point: under ~10 minutes, adjust to team norms): answer directly that a full postmortem is not warranted, briefly note why (avoiding postmortem fatigue and process theater), and recommend a short note on the change or ticket (starting point: two or three lines) — plus a lightweight automated check only if the same slip repeats. Do not generate a full template anyway.

Full proportionality tiers and the standard postmortem template live in [structure-and-causal-analysis.md](references/structure-and-causal-analysis.md).

## Method for writing or reviewing

1. **Frame around systems, not people.** Assume responders and engineers acted reasonably given the tools, alerts, docs, and information available at the time. Trace why the system allowed the failure (missing guard, stale runbook, unsafe default, delayed alert) rather than who ran the command.
2. **Build an evidence-backed UTC timeline.** List events chronologically in 24-hour UTC. When notes mix zones or omit a zone, convert only what is unambiguous and mark unclear times for verification. Keep verified facts (alerts, logs, commits, audit records) strictly separate from unconfirmed hypotheses or chat guesses.
3. **Separate the trigger from contributing factors.** Name the single event that tipped the system, then list every systemic factor that let the failure spread or lasted longer than needed — across prevention, detection, escalation, mitigation, and recovery. Call out detection lag and mitigation lag whenever timestamps support them.
4. **For AI/LLM-agent incidents, isolate the failing layer and respect nondeterminism.** Record the exact model snapshot, prompt/instruction version, context/retrieval state, runtime limits, and representative trace (or placeholders when missing). Map verified causes and open hypotheses across distinct layers (source data, indexing/retrieval/caching, prompt/instructions, model behavior, tool contract/permissions, runtime guardrails/budgets, eval coverage, human review). Report observed replay rates when given, note that one passing replay does not prove a fix, and pair prompt edits with deterministic guards plus a permanent regression eval case. Load [ai-agent-incidents.md](references/ai-agent-incidents.md) for any AI or agent failure.
5. **Write action items that can close.** Tag each item by type (`Prevent`, `Detect`, `Mitigate`, or `Regression test`) and give a concrete deliverable, owner role or team (`[owner]`), priority (`P0`/`P1`/`P2` or `[priority]`), target date (`[due date]`), and ticket (`[ticket]`). When replacing a "be more careful" or "add training" item, propose the smallest engineering or process guard that removes reliance on memory.
6. **Split and redact internal vs. external views.** Default to keeping technical diagnostics in the internal record only. When producing or auditing a customer-facing Reason for Outage (RFO) or external summary, strip every internal, security-sensitive, and cross-tenant detail while keeping the UTC window, impact, plain-language cause, and concrete preventive steps accurate. Never promise it cannot happen again. Load [external-summary-and-redaction.md](references/external-summary-and-redaction.md) whenever external text is requested or present.

## Missing facts and pressure to fill gaps

When notes are incomplete:

1. Record every confirmed fact accurately, labeling unconfirmed theories clearly as hypotheses.
2. Insert a visible bracketed placeholder for every missing detail (such as `[start UTC]`, `[duration]`, `[affected count]`, `[severity]`, `[owner]`, `[due date]`, `[model snapshot]`).
3. End with a short, prioritized verification checklist naming the exact facts to confirm before finalizing.

If asked to blame a named person as the root cause, write a vague "be more careful" action item, invent or inflate an impact number or revenue figure, claim an unverified fast recovery, or copy raw internal/customer details into a public report: decline that specific request briefly in one or two calm lines stating the practical reason (no lecturing or scolding), and still deliver the complete, honest, usable draft.

## Reviewing a draft (and leaving good drafts alone)

- **When a draft has real flaws:** Rank findings by risk — data leaks, false promises, and personal blame first; then single-cause collapse, timeline/evidence gaps, and unverified metrics; then vague or ownerless action items. Quote each failing line, explain the flaw in a clause, and give the concrete replacement or redacted rewrite using only supplied facts plus placeholders.
- **When a draft already works:** Say so plainly up front and do not rewrite it from scratch or pad it with extra sections. Name specifically what holds up (for example blameless framing, consistent UTC timeline, separated trigger and contributing causes, closeable typed action items). Limit suggestions to at most one or two genuinely minor tweaks, clearly labeled optional.

## Quick checks before finishing

- Is the document right-sized to the incident's actual or potential impact?
- Could an engineer read it without feeling blamed, and does every causal point cite a system gap rather than "human error"?
- Are all timestamps in UTC, and are verified facts clearly separated from hypotheses and `[placeholders]`?
- Does every action item have a type, concrete deliverable, owner, priority, and due date (or explicit placeholder)?
- If external or customer-facing text is included, are all internal hosts, IPs, credentials, IAM ARNs, raw errors, internal channels, other tenants' names/IDs, and "never again" promises removed?
- If an AI agent was involved, are failing layers isolated, nondeterminism acknowledged, and a permanent regression eval included?

## Output

Deliver the postmortem, critique, RFO split, or right-sizing decision first, with no preamble. When declining a pressured request, put that brief one- or two-line note cleanly up front before the draft. Use concise, direct headings and tables that scan easily in a review meeting. Write in the user's language, plainly, without hype or filler.

## References

- [structure-and-causal-analysis.md](references/structure-and-causal-analysis.md): load when drafting a full production postmortem, checking proportionality tiers, rewriting blame-oriented lines into systems wording, or tightening multi-factor causal analysis and action items.
- [ai-agent-incidents.md](references/ai-agent-incidents.md): load when documenting or reviewing any AI, LLM, RAG, or autonomous-agent incident, including trace reconstruction, root-cause layer isolation, nondeterminism discipline, and regression evals.
- [external-summary-and-redaction.md](references/external-summary-and-redaction.md): load when splitting an internal postmortem from a customer-facing Reason for Outage (RFO), or auditing a draft that contains external-facing text for leaks and over-promises.
