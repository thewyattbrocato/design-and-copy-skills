This draft is clean and readable (the synopsis and table order match, and leading with a `--dry-run` example is good practice), **but I wouldn't merge it as written**—there are several gaps and wording issues visible in the text itself, plus unverified behavioral claims I couldn't check against the repo (`run_command` is blocked by a deny rule here, and no `README.md` exists at the workspace root).

### Fix in the doc before merging

1. **Specify the duration format for `--older-than`**
   - Giving only `e.g., 24h, 7d` leaves users guessing which units work (`s`, `m`, `h`, `d`, `w`?), whether compound/fractional values work (`1d12h`, `1.5d`), what minimum/maximum values are allowed (`0`, negative values, any upper cap), and whether the boundary is strict (`>`) or inclusive (`>=`).
   - Tighten the phrasing: a timestamp isn't literally "older than a duration"—say "last accessed more than this long ago" (or similar).

2. **Make terminology consistent (`artifacts` / `entries` / `files` / `deletions`)**
   - The summary says "cached build artifacts", `--older-than` and Example 2 say "entries", `--dry-run` and exit code `2` say "files", and Example 1 says "deletions".
   - Pick one term or define what an "entry" covers—specifically whether `dredge prune` deletes files only, or also directories, metadata/index files, and symlinks, and whether it prunes empty parent directories.

3. **Close the gaps in exit codes**
   - `1` ("Invalid flag or unreadable cache directory") doesn't explicitly cover invalid flag *values* (e.g., `--older-than foo`), missing arguments, unknown subcommands, unexpected positional args, or a cache directory that **does not exist** (vs exists but isn't readable).
   - `2` ("Partial failure; one or more files could not be deleted") is ambiguous if **all** matching deletions fail, or if an unreadable subdirectory is encountered mid-walk. Clarify whether those return `1` or `2`.
   - State what happens on a successful no-op (nothing matches) and on `--dry-run` with unreadable entries.

4. **Document destructive/operational behavior**
   - Note whether it **deletes immediately without confirmation** and whether deletion is **permanent** (not moved to trash).
   - Replace "inspect" in `--cache-dir`'s description ("Override the cache directory to **inspect**") with "prune" or "target"—"inspect" sounds read-only.
   - Document traversal scope (recursive vs top-level), **symlink handling** (whether symlinks are unlinked or followed—critical for a delete command), and behavior when run concurrently with active builds.
   - Document **output**: what prints in `--dry-run` vs normal mode, stdout vs stderr, format (one path per line? absolute vs relative? summary count/bytes freed?).

5. **Expand the options & examples**
   - Clarify `--dry-run` syntax: `Type: boolean` / `Default: false` implies `--dry-run=false` might be accepted. If it's a presence-only switch, say so (or document accepted forms like `--flag=<value>`).
   - Clarify `--cache-dir`: whether `~` is expanded by the CLI or only the shell, and whether missing directories error out or no-op.
   - Add an example using `--cache-dir` (it's the only option without one) and consider adding sample output for `--dry-run`.

6. **Surface the timestamp basis in the summary (and the `atime` caveat if accurate)**
   - The intro says "older than a given age" without saying *which* timestamp defines age until the options table.
   - If it truly uses **last access time (`atime`)**, add a brief note that filesystems mounted with `noatime` or `relatime` may not update `atime` on every read, so recently used artifacts can still look old (or appear stale).

---

### Verify against the implementation before merging

Because I couldn't inspect the `dredge` source code or `--help` output, confirm each of these facts directly:

- **`atime` vs `mtime`**: Confirm it really checks last access time and not modification time.
- **Duration parser & bounds**: Confirm `d` is supported (some standard parsers like Go's `time.ParseDuration` don't support `d`) and that `45d` in the first example is within any valid range.
- **Default cache path & overrides**: Confirm `~/.cache/dredge` is literally the default across OSes, and check whether `XDG_CACHE_HOME`, platform dirs (e.g., macOS `~/Library/Caches`), env vars (like `DREDGE_CACHE_DIR`), or config files take precedence.
- **Exit code numbering**: Confirm `1` really covers invalid flags and `2` covers delete failures—many CLIs use the opposite (`2` for usage/flag errors, `1` for runtime errors).
- **Undocumented flags/args**: Check for short aliases (e.g., `-n`), global `dredge` flags (`--quiet`, `--verbose`, `--json`, `--help`), and how positional arguments are handled.
- **Dry-run side effects**: Confirm `--dry-run` neither creates a missing cache dir nor mutates locks/timestamps.

### Minor style nits

- In `## Synopsis`, a fenced code block (matching the examples) wraps more cleanly than a long inline code span if your docs site has narrow viewports.
- In Example 2 ("Remove entries older than the default 14 days:"), restate "without prompting" if that's how it behaves, so copy-paste users aren't surprised.

If you paste the command's source file or `--help` output, I can verify these items directly and return a ready-to-merge rewrite.
