This review is based only on the pasted markdown—no `dredge` source, spec, or repo files are available here to inspect (`README.md` and `AGENTS.md` aren't in the workspace, and shell commands are blocked), so I can't verify whether the flags, defaults, parser, or exit codes match the actual binary.

### High-priority gaps before merging

1. **Age vs. last access time (`atime`) mismatch and caveat**
   - The summary and second example say "older than [a given age / 14 days]", while `--older-than` specifies "last access time". Align them.
   - State whether this uses filesystem `atime` or metadata maintained by `dredge`. If it's filesystem `atime`, warn about `noatime`/`relatime` mounts (common on Linux/containers), where reads may not update `atime` as users expect.

2. **Undefined `duration` syntax and boundary rules**
   - The table lists type `duration` with only `24h`, `7d`, `14d`, and `45d` shown. Explicitly list every accepted unit (e.g., `s`, `m`, `h`, `d`, `w`) and whether compound durations (`1d12h`), decimals (`1.5d`), or `0` are accepted—readers can't infer this (for example, Go's `time.ParseDuration` does not accept `d`).
   - Clarify whether `1d` means 24 hours or a calendar day, whether the comparison is strictly `>` or `>=`, and whether negative or out-of-range values are rejected.

3. **Missing destructive-command and traversal semantics**
   - Terminology shifts between **cached build artifacts** (summary), **entries** (`--older-than`, example 2), and **files** (`--dry-run`, exit code `2`). Specify whether `prune` recurses into subdirectories, removes empty parent directories, or cleans up index/metadata files.
   - Document **symlink handling** (ignored, link removed without following, or followed).
   - State that `prune` is non-interactive (no confirmation prompt, since there is no `--yes`/`--force` flag) and note whether `--cache-dir` is validated as a `dredge` cache rather than pruning arbitrary old files in any passed path.
   - If relevant, note behavior when a build uses the cache concurrently (locking/skipping vs. unsafe).

4. **No output specification**
   - `--dry-run` says "Print files that would be removed", without saying where (`stdout` vs. `stderr`) or in what format (one path per line? absolute or relative? sizes/summary? newline- vs. NUL-delimited?).
   - Normal (non-`--dry-run`) output isn't documented at all—silent, deleted paths, or summary?

5. **Incomplete and ambiguous exit codes**
   - **Missing directory:** Is a non-existent `--cache-dir` exit `0` (nothing to prune) or `1` (error)?
   - **All failures vs. partial failure:** Exit `2` says "Partial failure; one or more files could not be deleted." Clarify what happens if *all* matching deletions fail (`2` or `1`), whether `prune` continues past the first failure and logs failing paths to `stderr`, and what an unreadable subdirectory mid-walk returns.
   - **Other exit-`1` cases:** Clarify invalid flag *values* (bad duration, negative value), missing values, unexpected positional arguments, and `--cache-dir` pointing to a regular file.
   - **`--dry-run` exit code:** Confirm it exits `0` when matching files exist (and whether it can ever exit `2` for permission issues).
   - **Convention check:** Confirm `1` (usage + unreadable dir) vs. `2` (partial failure) matches the implementation—many CLIs reserve `2` for usage errors and `1` for runtime errors, so callers may be surprised if this isn't intentional.

6. **`--cache-dir` resolution rules**
   - Clarify whether `~/.cache/dredge` is literal on all platforms or if it follows `XDG_CACHE_HOME` on Linux / platform dirs on macOS and Windows.
   - Document whether any env var (e.g., `DREDGE_CACHE_DIR`) or config file sets the default that `--cache-dir` overrides.
   - Clarify whether the CLI expands a leading `~` itself (important when quoted or invoked without a shell).

### Wording and syntax fixes

- **`--cache-dir` description:** `"Override the cache directory to inspect."` is misleading because normal mode deletes from it. Use `"Override the cache directory to prune (or inspect with --dry-run)."`
- **`--older-than` description:** `"whose last access time is older than this duration"` mixes a timestamp with a duration. Prefer `"not accessed within the last <duration>"` (e.g., `"Delete entries not accessed for more than this duration."`).
- **Example 1 lead-in:** `"Preview deletions older than 45 days:"` reads like past deletions. Prefer `"Preview which cached artifacts have not been accessed for more than 45 days:"` (matched to your final wording).
- **`--dry-run` type vs. synopsis:** The synopsis shows a bare switch (`[--dry-run]`), while the table says `boolean` / `false`. Clarify whether `--dry-run=true`/`false` is accepted or whether it takes no argument.
- **Synopsis gaps:** Note whether `--flag=value` syntax is accepted, and link or mention global flags (e.g., `--help`/`-h`) if any exist.

### Examples

- Add an example for `--cache-dir` (it's the only flag without one).
- Consider showing a non-day duration (e.g., `24h`) and a short sample output block for `--dry-run`.
- Putting `--dry-run` before bare `dredge prune` is a reasonable safety choice for a destructive command; keep it intentional.

### Verify against the actual CLI before merging

- Exact flag names, `--flag=value` and `--dry-run=<bool>` parsing, and whether `45d` is within any upper bound
- Actual `atime` vs. `mtime` vs. internal-index behavior
- Exact exit codes for invalid values, missing `--cache-dir`, unreadable subdirectory, and all-failed deletions
- Exact `stdout`/`stderr` output for both default and `--dry-run` runs

If you paste the implementation (or `dredge prune --help` and confirm the behaviors above), I can verify accuracy and draft a clean replacement.
