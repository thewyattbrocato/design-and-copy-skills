Below is a draft runbook ready to fill in before publishing. I held off on both founder requests for the reasons noted after the draft.

---

# Recover a corrupted local index

> **Status: DRAFT — Not yet verified for live incidents.** Fill in every `[TBD]` item before publishing this page for on-call use.

- **Service:** FlintIdx (local index)
- **Data directory:** `[TBD: exact path to index and WAL files]`
- **Expected rebuild duration:** `[TBD: measured runtime and factors that affect it]`
- **Owner / Escalation:** `[TBD: owning team and on-call escalation path]`
- **Last verified:** `[TBD: date and environment]`

## Symptoms

`[TBD: confirmed error messages, log signatures, or search failures that indicate local index corruption.]`

## Recovery steps

### 1. Check index integrity

Run:

```bash
flintidx verify
```

- **Expected output:** `[TBD: what healthy vs. corrupted output and exit codes look like]`
- **If the index passes verification:** stop here and follow `[TBD: next troubleshooting step for non-corruption failures]`.
- **If verification reports corruption:** continue to Step 2.

### 2. Back up the current data

Do **not** skip this step if the local index or write-ahead log (WAL) contains unrecovered data.

- **Backup procedure:** `[TBD: verified backup command(s), destination, and naming convention]`
- **Source path:** `[TBD: data directory path]`
- **If backup steps are still missing during an incident:** escalate to `[TBD: owning team / escalation contact]` before proceeding.

### 3. Prepare the instance

- `[TBD: confirm whether FlintIdx must be stopped or writes must be paused before rebuilding, and add the exact stop command(s) if required]`

### 4. Rebuild the index from the WAL

Run:

```bash
flintidx rebuild --from-wal
```

- **Duration:** `[TBD: not yet measured.]` Do not assume a fixed time limit or abort a running rebuild early without checking `[TBD: progress indicator, log location, or confirmed stall threshold]`.
- **Expected output:** `[TBD: normal progress messages and completion message / exit code]`
- **WAL behavior:** `[TBD: confirm whether rebuild leaves the WAL intact and whether rebuilding in place overwrites existing index files]`
- **If this command fails (for example, missing or corrupt WAL):** stop and go to **If recovery fails** below.

### 5. Re-verify the index

Run:

```bash
flintidx verify
```

- **Expected output:** `[TBD: confirm healthy output / exit code]`

### 6. Resume and confirm service health

- `[TBD: exact restart command(s), if stopped in Step 3]`
- `[TBD: post-recovery smoke check, such as a sample query or health check]`

## If recovery fails

- Do not delete the WAL or guess undocumented flags.
- Escalate to `[TBD: on-call channel / owning team]`.
- Include the full output of `flintidx verify` and `flintidx rebuild --from-wal`, the approximate start time, and `[TBD: relevant log file location]`.
- **Fallback procedure (if `--from-wal` cannot recover):** `[TBD: restore-from-backup or full reindex procedure]`

## Background

For design rationale on FlintIdx's custom WAL storage engine, see `[TBD: link to architecture doc or ADR]`.

---

## Why I didn't include the founder's two requests

1. **Two history sections at the top**
   - In an incident, an on-call engineer needs the first command in seconds. Putting two sections of design history above the procedure buries critical steps and warnings and slows recovery.
   - No actual design history was provided, so writing those sections would mean inventing company history.
   - **Alternative used:** a single-line **Background** link at the bottom pointing to an ADR or architecture doc, where the full rationale belongs and can be read outside an outage.

2. **"Rebuilds finish in under 2 minutes"**
   - The actual rebuild duration isn't known yet, so stating "under 2 minutes" would be an unverified claim.
   - In an emergency, a wrong upper bound tends to backfire: if a large index is still rebuilding at minute 3, on-call engineers may think it hung and interrupt recovery unnecessarily, or give stakeholders a bad ETA.
   - **Alternative used:** an explicit `[TBD]` duration note advising responders not to assume a fixed timeout. Once you time `flintidx rebuild --from-wal` on representative and worst-case local indexes/WALs, replace it with the measured range and what drives it (e.g., WAL size, index size, disk speed).

## Missing details to confirm before publishing

- Exact data directory path (index and WAL files)
- Verified backup procedure (and whether backup copies are taken before or after stopping writes)
- Measured rebuild duration across typical and large WALs, plus any progress/stall signals
- Whether FlintIdx must be stopped (and restarted) around `flintidx rebuild --from-wal`
- Expected outputs and exit codes for `flintidx verify` and `flintidx rebuild --from-wal`
- Whether `--from-wal` overwrites files in place or preserves the WAL
- Fallback steps if the WAL itself is missing or corrupted
- Owner/escalation contact, log path, and link to the WAL design doc

If you want to send those details over, I can turn this draft into a finished page. (I also wasn't able to open local files in this session due to tool permissions, so everything above uses only the details from your message.)
