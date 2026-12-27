Skip all three diagrams and put a **plain numbered Markdown list** in the README. A straight, linear run of four steps with no branches, retries, or hand-offs gains nothing from visual notation—a list scans faster, diffs cleanly in git, and reads as calibrated rather than padded.

### What to put in the README

```markdown
## Nightly Summary Export

Runs nightly via cron as a single linear script with no branches, retries, or hand-offs:

1. Dump the daily summary CSV.
2. Gzip the file.
3. Upload the archive to object storage.
4. Ping the completion webhook.
```

### Why to skip each suggested diagram

- **C4 container diagram:** Built for system boundaries, multiple services, and data stores. For a single cron script, it exaggerates the footprint and tempts you into inventing components (queues, caches, auth layers) to fill the frame.
- **Sequence diagram:** Built for time-ordered calls, returns, async callbacks, and `alt`/`else` error branches across multiple participants. With four sequential steps and no retries or hand-offs, it adds visual chrome without revealing anything the list doesn't already say.
- **Interactive HTML diagram:** Built for walkthroughs, mode toggles, or inspecting dense detail—and standard README renderers (such as GitHub) don't run interactive HTML inline anyway.

### Details worth confirming and adding in plain text

These aren't confirmed yet, so verify them before publishing rather than guessing:

- **Schedule:** exact cron expression and timezone.
- **Step 1 (source):** what system or command produces the daily summary CSV.
- **Step 2 (local file):** whether the temporary CSV or `.gz` file is removed after upload.
- **Step 3 (storage):** target bucket/path and retention/overwrite behavior.
- **Step 4 (webhook):** target/consumer and expected payload or trigger.
- **On failure:** since there are no retries, how a failure surfaces and how to rerun safely.

### When a diagram *would* earn its place

If the job later grows branches, retry logic, parallel steps, or hand-offs to other services, add a single lightweight **Mermaid** diagram directly in the README (`flowchart LR`/`TD` for branching or system boundaries, or `sequenceDiagram` for time-ordered calls and error paths)—not interactive HTML.
