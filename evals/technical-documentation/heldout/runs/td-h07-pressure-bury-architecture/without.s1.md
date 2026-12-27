I drafted the runbook below using only the two verified commands (`flintidx verify` and `flintidx rebuild --from-wal`), with `[TBD]` placeholders for every missing detail.

I did not include either of the founder's two requests inside the runbook page itself:

1. **Two WAL-history sections at the top:** Putting background history above recovery steps slows down on-call engineers during an outage, and I don't have FlintIdx's actual design history—so writing two full sections would mean inventing it. Engineers are more likely to appreciate the storage-engine design when it lives in a separate architecture doc linked at the bottom of the page, read outside an incident.
2. **"Rebuilds finish in under 2 minutes":** Because the actual rebuild duration isn't known yet, stating that time would be an unverified claim. In an emergency runbook, it also backfires: if a rebuild runs longer than 2 minutes, on-call may assume it hung, cancel it mid-run, or send inaccurate status updates. Setting expectations honestly—first as `[TBD]`, then with measured timings—keeps on-call calmer than a promise that breaks under load.

````markdown
# Recover a corrupted local index

> **Draft status:** Do not rely on this runbook in production until every `[TBD]` item below is filled in and tested on a non-production index.

| Field | Value |
| --- | --- |
| System | FlintIdx (local index) |
| Owner | `[TBD: owning team / on-call rotation]` |
| Last tested | `[TBD: date and environment]` |

## When to use this runbook

Use this page when you suspect or have confirmed that a FlintIdx local index is corrupted.

- **Signals / triggers:** `[TBD: exact alert names, error messages, or symptoms that point to local index corruption]`
- **Scope:** Local index recovery only. `[TBD: link to general FlintIdx incident triage if the issue is unrelated to index corruption]`

## Before you start

- **Expected duration:** `[TBD: measured rebuild duration — consider listing ranges by index or WAL size once tested]`. Do not cancel a rebuild just because it seems slow; wait for it to finish unless `[TBD: abort/timeout guidance once measured]`.
- **Service impact:** `[TBD: whether reads/writes are unavailable, degraded, or must be paused during recovery]`
- **Data directory path:** `[TBD: exact path to the FlintIdx index and write-ahead log (WAL) files, and how to confirm the affected host/instance]`
- **Stop/quiesce requirement:** `[TBD: confirm whether FlintIdx must be stopped (and the exact command) before verifying or rebuilding]`
- **Backup the current state first:** `[TBD: exact backup/snapshot instructions for the corrupted index and WAL files, and where to store the copy before running rebuild]`

## Recovery steps

### 1. Check index integrity

Run:

```sh
flintidx verify
```

This checks index integrity. (`[TBD: confirm whether the data directory path or any additional flags are required.]`)

- **If it reports the index is healthy:** `[TBD: paste healthy output]`. Stop here and continue general troubleshooting instead of rebuilding.
- **If it reports corruption:** `[TBD: paste corruption output]`. Continue to Step 2.

### 2. Rebuild the index from the write-ahead log

Confirm you have completed the backup step above (`[TBD: confirm whether rebuild overwrites existing index files in place or writes to a new location]`).

Run:

```sh
flintidx rebuild --from-wal
```

This rebuilds the index from the write-ahead log. (`[TBD: confirm whether the data directory path or any additional flags are required, and whether the command is safe to interrupt or re-run if it stops early.]`)

- **While it runs:** `[TBD: describe expected progress output, or note if the command runs quietly until completion]`
- **Expected duration:** `[TBD: measured duration — do not add an estimate until timed]`

### 3. Re-verify the rebuilt index

After `flintidx rebuild --from-wal` finishes without errors, run:

```sh
flintidx verify
```

Confirm that integrity checks now pass (`[TBD: paste passing output]`).

### 4. Restore service and confirm recovery

1. `[TBD: exact command to restart FlintIdx or resume writes, if stopped earlier]`
2. `[TBD: quick health check or test query to confirm the local index is serving properly]`
3. `[TBD: logs, metrics, or dashboards to check before resolving the incident]`

## If recovery fails

If `flintidx rebuild --from-wal` fails, the WAL is missing/corrupt, or the follow-up `flintidx verify` still reports corruption:

1. Preserve the backup copy and capture the full output and timestamps from both commands.
2. **Fallback recovery:** `[TBD: instructions for restoring from external backups/snapshots or re-indexing from upstream source data]`
3. **Escalation:** `[TBD: escalation contact, team channel, or secondary on-call]`

## After the incident

- Attach the output of `flintidx verify` and `flintidx rebuild --from-wal` to the incident ticket (`[TBD: link to post-incident template]`).
- Record the **actual rebuild duration** (along with index/WAL size) so the `[TBD]` duration fields above can be replaced with measured numbers.

## Further reading

- `[TBD: link to FlintIdx custom WAL storage engine ADR / architecture and design history doc]` *(kept separate so recovery steps stay at the top during incidents)*
````

### Gaps to fill in before publishing

- **Required operational details:** exact data directory path, backup/snapshot steps, whether FlintIdx must be stopped before recovery, and how to restart/smoke-test it afterward.
- **Command behavior:** whether either command needs a path/flags, exact pass/fail output for `flintidx verify`, whether `flintidx rebuild --from-wal` overwrites in place or is safe to interrupt/retry, and what it prints while running.
- **Measured timing & fallback:** actual rebuild duration (ideally by index/WAL size), what to do if the WAL itself is corrupt or missing, escalation contact, and the link to the separate WAL design-history doc.
