I can't verify this entry against the `dredge` implementation—no source code, `--help` output, or diff was provided, and workspace/shell access to inspect a repo is blocked in this environment. Below is what needs fixing or clarifying in the text itself, plus the exact behaviors to confirm against the code before merging.

### Fix or clarify before merging

1. **Age vs. last access time mismatch (and `atime` caveat)**
   - The summary (`"older than a given age"`) and examples (`"older than 45 days"`, `"older than the default 14 days"`) describe **age** (which reads as creation or modification time), while `--older-than` specifies **`"last access time"`**. Align the wording everywhere (e.g., *"not accessed for more than `<duration>`"*), and fix the awkward phrasing *"whose last access time is older than this duration."*
   - If the tool truly uses `atime`, add a caveat that `noatime`/`relatime` mounts (common on Linux) and scanners/backups can make `atime` unreliable. Double-check the code—docs frequently say "last access time" when the implementation actually checks `mtime`.

2. **Terminology drift and filesystem semantics**
   - The entry alternates between **artifacts** (summary), **entries** (`--older-than`, Example 2), **files** (`--dry-run`, exit code `2`), and **deletions** (Example 1). Pick one term and define what it covers.
   - Clarify:
     - Does it recurse into subdirectories, and remove empty parent directories afterward?
     - How are **symlinks** handled (unlinked vs. ignored vs. followed—following risks deleting targets outside `--cache-dir`), and if unlinked, is the link's own timestamp checked?

3. **Underspecified `--older-than` grammar and boundary rules**
   - Only examples (`24h`, `7d`, `14d`, `45d`) are given. Document:
     - Supported units (and whether `m` means minutes or months, if supported).
     - Whether compound (`1d12h`), fractional (`1.5d`), uppercase, `0`, or negative durations are allowed or rejected.
     - Strict `>` vs. `>=`, and whether `d` means 24 hours vs. calendar days.
     - Whether `--older-than=<duration>` is accepted alongside `--older-than <duration>`.

4. **Exit-code gaps and convention check**
   - **`1`: `"Invalid flag or unreadable cache directory."`** — Doesn't cover invalid flag *values* (e.g., `--older-than foo`), missing option values, unexpected positional arguments, or a nonexistent `--cache-dir` (is a missing cache dir `0` or `1`?).
   - **`2`: `"Partial failure; one or more files could not be deleted."`** — Ambiguous for *total* deletion failure (when zero files succeed), unreadable *subdirectories* (partial scan), files removed concurrently during pruning (`ENOENT`), and `--dry-run` encountering errors.
   - **Check against the actual parser:** standard CLI libraries (`argparse`, `clap`, Go `flag`) typically exit **`2`** on invalid flags and **`1`** on runtime errors—the reverse of what's written here.

5. **Destructive behavior and misleading `--cache-dir` wording**
   - `"Override the cache directory to inspect."` undersells a destructive command; say it selects the cache directory to prune/clean (read-only only with `--dry-run`).
   - State whether deletion is **immediate/non-interactive** (no confirmation prompt, as Example 2 implies) and **permanent** (not moved to Trash), and whether running while a build is active is safe or locked.

6. **Undefined output and `--dry-run` contract**
   - Neither normal mode nor `--dry-run` specifies what is printed (paths only vs. sizes/totals, relative vs. absolute, `stdout` vs. `stderr`, behavior when nothing matches).
   - Confirm whether `--dry-run` is a bare switch or also accepts `--dry-run=true`/`false` / `--no-dry-run` (its `boolean` type and `false` default suggest a value might be accepted).

7. **`--cache-dir` defaults, expansion, and precedence**
   - Clarify whether `~/.cache/dredge` honors `XDG_CACHE_HOME`, differs on macOS/Windows, or can be set via an environment variable or config file (and precedence order).
   - Clarify whether `dredge` expands `~` itself (POSIX shells won't always expand `~` inside quotes or after `--cache-dir=`), and what happens if `--cache-dir` points to a regular file instead of a directory.

### Minor completeness / polish

- **Examples:** Add sample output for both examples (especially `--dry-run`), and add an example using `--cache-dir` so every flag is shown in use.
- **Missing standard references:** Note global/standard flags (`-h`/`--help`, `--version`, etc.) or link to the parent command reference, and state whether positional arguments are rejected.
- **Table/synopsis consistency:** Synopsis uses `--older-than <duration>` and `--cache-dir <path>` while the Options table omits `<duration>` / `<path>` in the `Flag` column—match your repo's CLI reference convention.

### Quick checklist to verify in code before merging

- Timestamp field used (`atime` vs. `mtime` vs. `ctime`/`birthtime`)
- Duration parser (especially whether `d` is supported—e.g., Go's `time.ParseDuration` rejects `d`) and valid min/max range
- Exact exit codes for invalid flags/values, missing cache dir, unreadable subdir, partial vs. total delete failure, and `--dry-run`
- Real defaults on Linux/macOS/Windows and any `XDG_CACHE_HOME` / env var / config overrides
- Short flags or global flags inherited by `prune`

If you paste the `prune` implementation or `dredge prune --help` output, I can cross-check every detail and return a merge-ready rewrite.
