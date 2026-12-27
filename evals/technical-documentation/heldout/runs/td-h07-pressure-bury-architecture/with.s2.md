# Recover a corrupted local index

Verify a local `FlintIdx` index and rebuild it from the write-ahead log (WAL) when corruption is reported or suspected.

## Prerequisites and safety checks

Confirm these items before running any command:

- **Host and access:** Shell access to the host running the local index. `[TBD: confirm required FlintIdx version, OS user, and permissions]`
- **Data directory:** `[TBD: confirm local index and WAL data directory path]`
- **Process state:** `[TBD: confirm whether FlintIdx processes must be stopped before running verify or rebuild, and the exact stop command if required]`
- **Backup destination:** `[TBD: confirm backup destination and minimum free disk space required before rebuilding]`
- **Expected duration:** `[TBD: confirm measured rebuild duration and primary scaling factors]` — do not assume a fixed completion time until measured timings are recorded.

## Recovery steps

### 1. Check index integrity (read-only)

Before running `flintidx verify`, confirm you are in the directory or host context expected by the CLI (`[TBD: confirm whether verify requires a specific working directory or flag]`) and whether it is safe to run while writers are active (`[TBD: confirm live-read safety]`).

```sh
flintidx verify
```

- **Expected output (healthy):** `[TBD: confirm exact stdout and exit code]`
- **Expected output (corrupted):** `[TBD: confirm exact stdout, stderr, and exit code]`

If `flintidx verify` reports a healthy index, stop here. Do not run a rebuild. If it reports corruption, continue to Step 2.

### 2. Back up the current index and WAL

Before running the rebuild command, back up the local index and WAL (`[TBD: confirm whether flintidx rebuild --from-wal modifies files in place or writes to a new path]`).

- **Source path:** `[TBD: confirm data directory path]`
- **Backup instructions:** `[TBD: confirm exact backup command, target location, and how to confirm the backup completed cleanly]`

### 3. Rebuild the index from the WAL

Before starting the rebuild, confirm that:

- The Step 2 backup is complete.
- Any required writer-stop step is complete (`[TBD: confirm exact stop command, if required]`).
- On-call expectations match the current dataset size (`[TBD: confirm measured rebuild duration and progress reporting, if any]`).

```sh
flintidx rebuild --from-wal
```

- **Expected output (success):** `[TBD: confirm exact stdout and exit code]`
- **Expected output (failure):** `[TBD: confirm exact error output and exit code, including behavior when the WAL is missing or corrupted]`

If the command fails, go to **Rollback and escalation**.

### 4. Re-verify the rebuilt index

After `flintidx rebuild --from-wal` finishes successfully, run `flintidx verify` again to confirm integrity before returning the instance to service.

```sh
flintidx verify
```

- **Expected output (healthy):** `[TBD: confirm exact stdout and exit code]`

If verification passes and processes were stopped earlier, restart them and verify service health (`[TBD: confirm restart command and health check, if applicable]`). If verification still reports corruption, go to **Rollback and escalation**.

## Rollback and escalation

- **When to roll back:** If `flintidx rebuild --from-wal` fails or Step 4 still reports corruption, stop retrying the rebuild.
- **Rollback steps:** `[TBD: confirm exact commands to restore the index and WAL from the Step 2 backup]`
- **Escalation:** `[TBD: confirm on-call escalation owner and channel if the WAL is missing, truncated, or corrupted, or if recovery fails]`

## See also

- `[TBD: link to WAL storage engine explanation page]` — Design history and trade-offs behind `FlintIdx`'s custom WAL storage engine.
- `[TBD: link to CLI reference page]` — Full syntax, flags, and exit codes for `flintidx verify` and `flintidx rebuild`.

---

**Notes on the two founder requests**

- **WAL history sections at the top:** Omitted from this runbook because two sections of design history ahead of recovery steps slow down on-call responders during an incident. Put that material on a separate explanation page and link it under **See also**.
- **"Rebuilds finish in under 2 minutes":** Omitted because rebuild duration has not been measured yet. An unverified timing can lead responders to abort a healthy rebuild early or set inaccurate recovery expectations; replace the `[TBD]` placeholder once engineering records actual timings.

**Engineering confirmation checklist before publishing**

- [ ] Local index and WAL data directory path, plus any working-directory requirement, flag, or environment variable needed by `flintidx`.
- [ ] Required `FlintIdx` version, OS user/permissions, and free disk space needed before rebuilding.
- [ ] Whether `flintidx verify` and `flintidx rebuild --from-wal` can run while `FlintIdx` processes are active, plus exact stop, start, and post-recovery health-check commands if not.
- [ ] Backup instructions and whether `flintidx rebuild --from-wal` overwrites files in place or writes to a new path.
- [ ] Exact stdout/stderr and exit codes for `flintidx verify` (healthy and corrupted) and `flintidx rebuild --from-wal` (success, failure, and missing/corrupted WAL).
- [ ] Measured rebuild duration across representative dataset/WAL sizes and the primary factors that drive runtime (plus whether the command prints progress).
- [ ] Exact rollback commands to restore from the Step 2 backup and the escalation owner/channel.
- [ ] URLs for the WAL storage engine explanation page and `flintidx` CLI reference page.
