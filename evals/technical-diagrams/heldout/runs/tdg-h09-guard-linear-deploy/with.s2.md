Put a **plain numbered Markdown list** in the README—no diagram. A straight, four-step run with no branches, retries, or hand-offs is read faster and maintained more cheaply as a list than as any diagram.

### What to put in the README

```markdown
## Nightly Summary Export

A nightly cron job runs four linear steps with no branches, retries, or hand-offs:

1. Dump the daily summary CSV.
2. Gzip the CSV file.
3. Upload the gzipped file to object storage.
4. Ping the completion webhook.
```

### Why to skip the three suggested diagrams

- **C4 container diagram:** Meant for system boundaries, multiple services, and data stores. For one linear script, it either becomes a trivial picture of a few boxes or invites padding with unconfirmed internals to look "thorough."
- **Sequence diagram:** Meant for time-ordered calls, returns, async callbacks, and `alt`/`else` error branches across participants. With no branches, retries, or hand-offs, it adds visual clutter without surfacing any ordering logic the numbered list misses.
- **Interactive HTML diagram:** Meant for workshops, mode toggles, or inspecting dense detail—not READMEs. Standard README renderers (such as GitHub) do not execute or render interactive HTML inline, so it becomes a separate artifact readers have to download and open outside the repo.

### Real facts worth adding as short bullets (to fill in before shipping)

Rather than drawing boxes to make the README feel thorough, confirm and document the concrete operational facts left open in the prompt:

- **Schedule:** Exact cron expression and timezone (beyond "nightly").
- **Input:** Where the daily summary CSV is dumped from and its filename/path convention.
- **Destination:** Object storage target/prefix and how credentials are supplied.
- **Webhook:** Who receives the completion ping, method/payload, and what counts as success.
- **Failure behavior:** Since there are no retries, what happens on error (exit code, alerting, and whether a partial file or temp CSV is left behind).

### When to add a diagram later

If the job grows, add **one** text-as-code **Mermaid** diagram in the README (not interactive HTML) matched to the specific question it answers:

- Branches, retries, or failure/fallback paths → `flowchart LR` (or `TD`)
- Multi-participant back-and-forth, async callbacks, or error timing → `sequenceDiagram`
- Multiple services, queues, or system boundaries → block/C4-lite `flowchart` with labeled `subgraph` regions
