Put a **numbered Markdown list** in the README and skip all three diagrams. A straight, non-branching sequence with no retries, hand-offs, or parallel paths is easier to scan, review in git diffs, and keep accurate as plain text than as any diagram.

### Ready-to-use README section

```markdown
## Nightly Summary Export

Runs on a nightly cron schedule in four sequential steps (no branches, retries, or hand-offs):

1. Dump the daily summary CSV.
2. Gzip the CSV file.
3. Upload the gzipped file to object storage.
4. Ping the completion webhook.
```

### Why to skip the three suggested formats

- **C4 container diagram:** Useful for multi-service boundaries and data stores, not one script with two external touchpoints. Making it look "thorough" usually tempts people into adding unconfirmed boxes (databases, queues, schedulers, auth layers).
- **Sequence diagram:** Earns its place for time-ordered calls, returns, async callbacks, or error branches across several participants. Four straight steps hide nothing that a numbered list doesn't already show.
- **Interactive HTML diagram:** Wrong format for a README—it is harder to diff and review in pull requests, doesn't render inline in standard Git hosting READMEs, and is meant for dense walkthroughs or mode toggles rather than four static steps.

### Optional details to verify before adding in prose

If someone maintaining the script will need to operate or debug it, confirm these facts and add them as a short list or table below the steps (leave them out rather than guessing):

- **Schedule & timezone** the cron runs on.
- **CSV source** (where the daily summary is dumped from).
- **Object storage target** (bucket/container and path naming pattern).
- **Completion webhook** (target system/URL identifier and expected trigger payload, if any).
- **Failure behavior** (exit status, manual re-run command, or alerting—if none exist today, say so plainly).

### When to add a diagram later

Revisit this only if the job grows **branches, retries, failure/alert paths, parallel steps, async callbacks, or additional services**. At that point, add a single small, git-friendly **Mermaid** diagram inline in the README (`flowchart` for branches, `sequenceDiagram` for cross-service timing and errors)—not three overlapping views or interactive HTML.
