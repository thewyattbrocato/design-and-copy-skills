# Recover a corrupted local index

Use this runbook to check a suspected corrupted local FlintIdx index and rebuild it from the write-ahead log (WAL).

**Status:** Draft — do not publish until engineering fills every `[TBD]` item below.

## When to use

- You suspect the local FlintIdx index is corrupted (`[TBD: exact symptoms, alerts, or error messages that confirm corruption]`).
- **Expected rebuild duration:** `[TBD: measured duration, factors that drive it such as WAL/index size, and when to treat a rebuild as stalled]`.

## Prerequisites

Before running step 1, verify:

- You have shell access to the host that stores the affected index.
- The `flintidx` CLI is installed and accessible (`[TBD: confirm binary path, required OS user, and minimum supported version]`).
- You have located the FlintIdx data directory: `[TBD: data directory path]`.
- You know how `flintidx` resolves that data directory (for example, current working directory, config file, environment variable, or flag): `[TBD: confirm how commands target the data directory]`.
- The WAL files are present and readable: `[TBD: confirm whether the WAL lives inside the data directory or at a separate path]`.
- Sufficient free disk space is available for a backup copy and the rebuild: `[TBD: required free space or multiplier]`.
- You have confirmed whether writes or the FlintIdx process must be stopped before running `verify` or `rebuild`: `[TBD: confirm live-traffic safety]`.

## Recovery steps

### 1. Check index integrity

Before changing any files, confirm you are targeting the intended host and data directory (`[TBD: data directory path]`), and follow the confirmed live-traffic rule for `verify` (`[TBD: confirm whether verify is strictly read-only and safe while serving writes]`).

Run the integrity check:

```sh
flintidx verify
```

Compare the output and exit code against the confirmed values:

- **Healthy index:** `[TBD: exact output and exit code]`. Stop here and do not run `rebuild --from-wal`. Investigate other causes (`[TBD: link to general troubleshooting guide]`).
- **Corrupted index:** `[TBD: exact output and exit code]`. Continue to step 2.
- **Command fails to run or cannot read the WAL:** Skip to [Rollback and escalation](#rollback-and-escalation).

### 2. Back up the data directory and WAL

Before rebuilding, copy the current index files and WAL so you can roll back if recovery fails. Do not overwrite prior known-good backups.

- **Backup command and destination:** `[TBD: exact backup procedure, retention location, and verification check]`.

### 3. Stop or isolate writes (if required)

If FlintIdx must be stopped or drained before rebuilding, run that procedure now.

- **Stop/drain command:** `[TBD: confirm whether writes must stop, exact command, and how to confirm nothing is still writing]`.

### 4. Rebuild the index from the WAL

Before running this command, confirm that step 2 (backup) succeeded and step 3 (write isolation, if required) is complete. Confirm whether this command modifies files in place or swaps atomically: `[TBD: confirm in-place vs. atomic behavior]`.

Run the rebuild:

```sh
flintidx rebuild --from-wal
```

- **Expected duration:** `[TBD: measured rebuild duration and factors affecting runtime]`. Do not interrupt the process based on an assumed time limit unless it meets the confirmed stall criteria: `[TBD: stall criteria]`.
- **Expected success output and exit code:** `[TBD: exact output and exit code]`.
- If the command fails, exits non-zero, or reports WAL corruption, go to [Rollback and escalation](#rollback-and-escalation).

### 5. Verify the rebuilt index

After step 4 finishes with success, run the integrity check again:

```sh
flintidx verify
```

Confirm the output and exit code match a healthy index: `[TBD: exact output and exit code]`. If the index still reports corruption, do not restart traffic; go to [Rollback and escalation](#rollback-and-escalation).

### 6. Restore service

Once step 5 passes, restart FlintIdx or re-enable writes if you stopped them in step 3, then confirm normal operation:

- **Start/resume command:** `[TBD: exact command]`.
- **Post-recovery health check:** `[TBD: query, metric, or readiness check confirming search works]`.

## Rollback and escalation

Use this section if `flintidx rebuild --from-wal` fails, the WAL is missing or corrupted, the rebuild meets the stall criteria, or step 5 still reports corruption.

1. Keep the backup created in step 2 untouched and avoid repeating `flintidx rebuild --from-wal` until the cause is understood (`[TBD: confirm whether retrying is safe]`).
2. To restore the pre-rebuild state (or recover from an earlier clean snapshot), follow: `[TBD: exact restore procedure and destination verification]`.
3. Escalate to `[TBD: owning team, on-call rotation, or escalation channel]` with:
   - Hostname and data directory path (`[TBD: data directory path]`)
   - Exact stdout, stderr, and exit codes from steps 1, 4, and 5
   - Confirmation of whether the backup from step 2 completed and its location

## Related documentation

- Custom WAL storage engine design and history: `[TBD: link to separate Explanation page]`.

---

**Notes on the two founder requests**

- **WAL storage engine history removed from the top:** An emergency runbook must put recovery steps first so on-call engineers under incident pressure do not have to scroll past design rationale. Place those two sections on a separate Explanation page and link it under **Related documentation**.
- **"Rebuilds finish in under 2 minutes" omitted:** No measured rebuild timing was provided, and stating an unmeasured duration can cause on-call engineers to kill a healthy rebuild early or miss escalation windows. Replace the `[TBD]` duration lines once engineering measures real rebuild times across representative data sizes.

**Before publishing: facts for engineering to verify**

- [ ] Exact data directory path, whether the WAL sits inside it or elsewhere, and how `flintidx` selects that path (CWD, config, env var, or flag).
- [ ] `flintidx` binary path, required OS user, minimum version floor, and free disk space requirement.
- [ ] Whether `flintidx verify` is strictly read-only and safe to run against a live index.
- [ ] Exact stdout, stderr, and exit codes for `flintidx verify` (healthy vs. corrupted) and `flintidx rebuild --from-wal` (success vs. failure).
- [ ] Whether `flintidx rebuild --from-wal` modifies the index in place or builds atomically, whether it accepts extra flags, and whether retrying after a failure is safe.
- [ ] Whether writers or the FlintIdx process must stop before verify/rebuild, plus exact stop, start, and post-recovery health-check commands.
- [ ] Backup and restore procedures, destinations, and verification steps.
- [ ] Measured rebuild duration (range and drivers such as WAL/index size), plus clear stall criteria before aborting.
- [ ] Exact symptoms/alerts that trigger this runbook and escalation contact/channel.
- [ ] URL for the separate Explanation page covering the custom WAL storage engine history (and link to the general troubleshooting guide).
