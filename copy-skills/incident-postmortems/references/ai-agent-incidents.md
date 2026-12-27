# AI and agent incident postmortems

Load this reference when documenting, investigating, or reviewing any incident involving an LLM, RAG pipeline, autonomous agent, or tool-calling workflow.

## Why agent incidents differ

Standard outage templates assume deterministic code paths. AI-agent failures combine probabilistic model outputs with mutable prompts, shifting retrieval indexes, external tool contracts, and runtime guardrails. Never label the root cause "the model hallucinated" or "the AI made a mistake" without isolating which layers failed to prevent, detect, or contain that output.

## Configuration and trace snapshot

Include a compact configuration block right after the summary, using visible placeholders for anything not yet retrieved from logs:

- **Model and snapshot ID:** exact pinned version (e.g., `[model snapshot]`), never just a brand name.
- **Prompt / instruction version:** system prompt identifier or commit hash (`[prompt version]`).
- **Tool schema & API versions:** relevant tool descriptions, permissions, and downstream service release (`[tool schema version]`).
- **Retrieval / index version (if RAG):** knowledge-base snapshot, embedding model, or cache version (`[index version]`).
- **Runtime guardrails:** max-steps cap, per-tool call budget, timeout, rate limit, or human-approval gate (explicitly note when unset).
- **Sampling / determinism settings:** only record values supplied in logs; never guess temperature or top-p.
- **Representative trace:** ordered UTC sequence for one verified failing run (input trigger, retrieved context IDs if applicable, tool calls with arguments/status, downstream responses, loop/stop events, and final output). Redact customer PII if any portion will be shared outside the engineering incident channel.

## Isolating the failing layers

Check every layer below and distinguish **confirmed causes** from **open hypotheses** when logs are still incomplete:

| Layer | Typical questions to verify |
| --- | --- |
| **1. Source data** | Was the underlying source record, article, or database row wrong, missing, or updated after the run? |
| **2. Indexing, retrieval & caching** | Did the re-index job fail or lag? Was a stale chunk cached or ranked above the newer source? |
| **3. Prompt & instructions** | Did the system prompt omit a boundary, conflict with another rule, contain stale facts, or instruct unbounded retries on non-terminal responses? |
| **4. Model behavior** | Given the exact prompt and context, did the model misread a status, fabricate a claim, ignore a constraint, or follow a prompt injection? |
| **5. Tool contract & permissions** | Did a tool description lag behind a real API change? Did the tool lack an idempotency key, schema validation, or least-privilege write restriction? |
| **6. Runtime guardrails & budgets** | Were max-steps, per-tool call limits, spend caps, or circuit breakers missing, unset, or too high? |
| **7. Eval & monitoring coverage** | Was there a regression eval for this input/response shape, a staleness check after catalog updates, or an anomaly alert on repeated tool calls or cost spikes? |
| **8. Human review & fallback** | Did a high-impact action execute autonomously without approval, and could responders quickly switch the agent to read-only or draft mode? |

## Nondeterminism discipline

- **Record observed replay rates** when available (e.g., reproduced in X of Y identical trials).
- **Never claim a single passing replay proves a fix.** Probabilistic behavior can pass once by chance while still failing on a fraction of runs.
- **Prefer deterministic controls over prompt wording alone.** For financial, destructive, or externally visible actions, enforce hard limits in the tool server or runtime (idempotency keys, server-side caps, permission gates, max-steps limits) rather than relying solely on telling the model not to repeat an action.
- **Require repeated trials before re-enabling autonomy.** State that the regression eval must run across multiple trials (plus check deterministic server-side checks) before restoring write permissions.

## Mandatory regression eval action item

Every resolved AI-agent postmortem should include a `Regression test` action item that freezes the failing input, context, and tool response (sanitized as needed) into a permanent automated eval case — or, for partial drafts, an explicit placeholder noting that the case will be added once the failing trace is confirmed.
