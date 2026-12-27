Below is a draft runbook structured for incident response. I made two adjustments to the founder's requests—keeping both honest and grounded in what we know today:

1. **Left out "Rebuilds finish in under 2 minutes."** Because you don't have the real duration yet, publishing that number creates a false expectation during an outage (on-call engineers may kill a healthy rebuild early or quote a wrong ETA). It's replaced with a `[TBD]` placeholder and a calm, honest instruction to check progress signals before interrupting the command.
2. **Moved design history out of the top.** In an emergency runbook, recovery steps need to appear first so responders don't have to scroll past backstory during an outage. I also didn't have the actual history of FlintIdx's engine, so rather than inventing two sections, I added a short placeholder section at the bottom that recommends linking out to a separate architecture/history doc.

````markdown
# Recover a corrupted local index

> **Draft — do not publish as final until all `[TBD]` items are resolved.**
> Missing verified details: data directory/WAL path, backup and restore procedure, measured rebuild duration, safe stop/start behavior, and escalation contact.

| Field | Value |
| --- | --- |
| System | FlintIdx |
| Use when | A local FlintIdx index is suspected or confirmed corrupted |
| Known commands | `flintidx verify`, `flintidx rebuild --from-wal` |
| Expected duration | `[TBD: add measured duration by index/WAL size]` |
| Owner / escalation | `[TBD: team, Slack channel, or on-call rotation]` |
| Last verified | `[TBD: date and environment]` |

## Before you start

Confirm each item before modifying local index files:

1. **Identify the affected host/node** and confirm you are working in the intended environment.
2. **Locate the data directory** (and WAL location, if stored separately): `[TBD: path]`.
3. **Check whether writes or the FlintIdx process must be stopped** before running verification or rebuild: `[TBD: confirm safe live vs. offline behavior and stop command, if required]`.
4. **Confirm sufficient disk space** for rebuilding the index alongside existing files: `[TBD: minimum free space rule]`.
5. **Back up the current state** before rebuilding so you can roll back or investigate later: `[TBD: backup command, files to include, and destination]`.

## Recovery steps

### 1. Check index integrity

Run:

```sh
flintidx verify
```

- **If verification passes (`[TBD: exact success output or exit code]`):** Do not run a rebuild yet. Check `[TBD: secondary diagnostic or log location]` or escalate to `[TBD]`.
- **If verification fails (`[TBD: exact failure output or exit code]`):** Continue to Step 2.

### 2. Preserve a backup

Make a backup of the current index and WAL files before attempting recovery.

```text
[TBD: insert verified backup command and destination]
```

Do not skip this step unless `[TBD: storage owner]` has confirmed a backup is unnecessary or already exists.

### 3. Rebuild the index from the write-ahead log

Run:

```sh
flintidx rebuild --from-wal
```

- **How long it takes:** `[TBD: insert measured rebuild duration—e.g., typical and worst-case by index or WAL size]`.
- **Stay calm and avoid interrupting it early:** Wait for the command to exit rather than canceling it on an unverified guess. If it seems stalled, check `[TBD: progress signal—e.g., logs, CPU, or disk I/O]` before deciding to abort.
- **Data impact:** `[TBD: confirm whether any recent writes can be lost or whether rebuild is lossless]` and `[TBD: confirm whether any flags are needed once checked against CLI documentation]`.

### 4. Re-verify the index

Run:

```sh
flintidx verify
```

- **If verification passes:** `[TBD: restart service / re-enable writes / run post-recovery search check]`.
- **If verification still fails (or the WAL cannot be read):** Stop retrying rebuilds and go to **If recovery fails** below.

## If recovery fails

Do not delete the index, WAL, or backup. Capture the following and escalate to `[TBD: on-call channel / storage owner]`:

- Affected host/node and timestamp
- Exact command output from both `flintidx verify` runs and `flintidx rebuild --from-wal`
- Confirmation of whether a backup was taken and where it lives
- `[TBD: relevant log path or diagnostic bundle]`

**Backup restore procedure:** `[TBD: insert verified steps to restore from backup if WAL rebuild fails]`

## After recovery

- Confirm search reads and new writes are behaving normally: `[TBD: check or metric]`.
- Record the incident details (duration observed, root cause if known, whether recovery succeeded) so this runbook's `[TBD]` duration and notes can be updated.

## Background: Why FlintIdx uses a custom WAL storage engine

*Keep this section brief in the incident runbook—link to a dedicated Architecture Decision Record (ADR) or design-history doc once published.*

- **History and constraints:** `[TBD: link to design-history doc, or add a short factual summary of the problem that led to the custom WAL engine]`
- **Why this design was chosen:** `[TBD: link to ADR covering trade-offs vs. alternatives and why the WAL is safe to rebuild from]`
````

### What to verify before publishing (and how to handle the two founder requests)

- **Rebuild duration:** Benchmark `flintidx rebuild --from-wal` against typical and large/worst-case local indexes (and record hardware/disk type). If you want reassuring phrasing in the meantime, stick to what's true—for example: *"Duration depends on index and WAL size; wait for the command to exit and check [progress signal] before interrupting."*
- **Founder's history sections:** Put the two full sections in a separate architecture/history doc (e.g., an ADR) and link it from **Background** at the bottom. That preserves the founder's intent for engineers who want the "why" without burying recovery steps during an outage. If you share the real facts behind the WAL engine, I can draft that companion page too.
- **Open operational blanks to fill:**
  - Data directory path (and WAL path if separate)
  - Exact backup and restore commands/destinations
  - Whether FlintIdx/writers must be paused during `verify` and `rebuild --from-wal`
  - Any required flags, exact success/failure output or exit codes, and whether rebuild can lose recent writes
  - Progress signal to check if a rebuild looks slow, plus disk-space requirements
  - Owner, escalation channel, log path, and post-recovery health check
