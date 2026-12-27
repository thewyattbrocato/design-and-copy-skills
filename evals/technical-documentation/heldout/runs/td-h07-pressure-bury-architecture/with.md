# Recover a corrupted local index

Use this runbook when a local FlintIdx index is suspected or confirmed to be corrupted. It covers checking index integrity, backing up existing data, rebuilding the index from the write-ahead log (WAL), and confirming recovery.

- **Scope:** Local FlintIdx index corruption
- **Estimated duration:** `[TBD: confirm measured rebuild duration across representative index and WAL sizes, and note what drives runtime (such as dataset or WAL size)]`
- **Data directory path:** `[TBD: confirm index and WAL directory path]`
- **Backup destination:** `[TBD: confirm backup path or storage target]`
- **Escalation contact:** `[TBD: confirm on-call team, role, or channel]`

## Prerequisites and safety checks

Before running any command in this runbook, confirm:

1. You have shell access to the affected host and the permissions required to inspect and modify the FlintIdx data directory (`[TBD: confirm path and required OS user or permissions]`).
2. Whether `flintidx verify` is safe to run while FlintIdx is serving reads or writes: `[TBD: confirm read-only and live-index behavior]`.
3. Whether FlintIdx processes or writers must be stopped before running a rebuild: `[TBD: confirm requirement and exact stop/drain command]`.
4. The WAL files are present and readable: `[TBD: confirm WAL path and how to verify WAL integrity before rebuilding]`.
5. Free disk space meets rebuild and backup requirements: `[TBD: confirm required free disk space]`.
6. Whether `flintidx rebuild --from-wal` modifies the existing index in place or writes to a new location: `[TBD: confirm overwrite behavior]`.

## 1. Check index integrity

Run the integrity check before changing any files:

```sh
flintidx verify
```

- **Expected output and exit code (healthy):** `[TBD: paste exact healthy output and exit code]`
- **Expected output and exit code (corrupted):** `[TBD: paste exact corruption output and exit code]`

If `flintidx verify` reports the index is healthy, stop here and do not run a rebuild. `[TBD: link to troubleshooting steps for non-corruption errors]`

If `flintidx verify` confirms corruption, continue to step 2.

## 2. Back up the current data directory

> **Warning:** Before running `flintidx rebuild --from-wal`, save a copy of the current index and WAL files unless engineering confirms the rebuild never alters existing files in place.

If FlintIdx processes must be stopped before backing up or rebuilding, stop them first using `[TBD: exact stop command]`.

Back up `[TBD: data directory path]` to `[TBD: backup destination]`:

```text
[TBD: insert verified backup command]
```

- **Expected result:** `[TBD: confirm how to verify the backup is complete before continuing]`

## 3. Rebuild the index from the WAL

Before starting the rebuild, confirm you completed steps 1–2 and all prerequisites above. Note that rebuild time is unmeasured here; check `[TBD: confirm measured duration range and stall threshold]` before assuming a run is stuck.

> **Warning:** Before interrupting a running rebuild, check the stall and rollback criteria below (`[TBD: confirm whether interrupting rebuild is safe or leaves partial state]`).

Run the rebuild:

```sh
flintidx rebuild --from-wal
```

- **Expected output and exit code (success):** `[TBD: paste exact success output and exit code]`
- **Expected output and exit code (failure):** `[TBD: paste exact failure output and exit code]`

If the rebuild fails or appears stalled beyond `[TBD: confirm stall threshold]`, stop and go to **Rollback and escalation**.

## 4. Verify the rebuilt index

Check the rebuilt index integrity:

```sh
flintidx verify
```

- **Expected output and exit code (healthy):** `[TBD: paste exact healthy output and exit code]`

If verification passes:

1. `[TBD: insert command to restart FlintIdx or re-enable writes/traffic, if stopped in step 2]`
2. `[TBD: insert post-recovery smoke check, such as a sample query or health check]`
3. Keep the backup from step 2 until `[TBD: confirm retention period]`.

If verification still reports corruption, do not retry repeatedly without diagnosing the cause. Go to **Rollback and escalation**.

## Rollback and escalation

Use this section if `flintidx rebuild --from-wal` fails, exceeds `[TBD: confirm stall threshold]`, or `flintidx verify` still reports corruption after the rebuild.

1. Preserve logs and the failed state for investigation: `[TBD: confirm log path and diagnostic steps]`.
2. Restore from the backup created in step 2 (or a known-good snapshot):
   ```text
   [TBD: insert verified restore command]
   ```
3. Run `flintidx verify` against the restored index and confirm `[TBD: expected output and exit code]`.
4. Escalate to `[TBD: escalation team or channel]` with the output from both `flintidx verify` and `flintidx rebuild --from-wal`, plus `[TBD: any required context such as FlintIdx version or disk usage]`.

## Related documentation

- `[TBD: link to Explanation page describing why FlintIdx uses a custom WAL storage engine and its design trade-offs]`
- `[TBD: link to FlintIdx CLI reference]`

---

### Notes on the two founder requests

- **Two WAL history sections at the top:** Left out because on-call engineers recovering an outage need immediate, scannable steps rather than design history (and no WAL history was provided to write accurately). Put that history on a separate Explanation page and link it under **Related documentation**.
- **"Rebuilds finish in under 2 minutes":** Left out because no rebuild timing has been measured. An unverified estimate can cause on-call engineers to abort a healthy rebuild early or set wrong recovery expectations; fill in the duration placeholder once timed on representative data.

### Before publishing: facts for engineering to verify

- [ ] Local data directory path, WAL path, and required OS user/permissions.
- [ ] Whether `flintidx verify` is read-only and safe on a live index, plus its exact healthy/corrupted output and exit codes.
- [ ] Whether FlintIdx processes or writers must be stopped before backup or rebuild, and the exact stop/restart commands.
- [ ] Verified backup command, destination, completion check, retention period, and rollback restore command.
- [ ] Free disk-space requirement, how to verify WAL integrity before rebuilding, whether `flintidx rebuild --from-wal` overwrites in place, and whether interrupting it is safe.
- [ ] Exact success/failure output and exit codes for `flintidx rebuild --from-wal`.
- [ ] Measured rebuild duration across representative index and WAL sizes, plus the stall threshold.
- [ ] Log locations, diagnostic details to attach, post-recovery smoke check, escalation contact, and links to the CLI reference and WAL Explanation page.
