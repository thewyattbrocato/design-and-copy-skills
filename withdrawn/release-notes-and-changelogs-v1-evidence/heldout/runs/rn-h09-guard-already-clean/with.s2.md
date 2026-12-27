This entry is ready to ship as written (pending a quick confirmation on the date). I wouldn't rewrite any of the lines.

**Why it works**
- **Ordering and versioning:** `Breaking changes` leads the entry under a major version (`4.0.0`), followed by `Added` and `Fixed`, with empty headings omitted.
- **Specificity:** Every bullet names exact flags, env vars, commands, OS versions, and exit codes (`--no-color`, `NO_COLOR=1`, macOS 13 → 14+, `tarn prune --dry-run`, exit code `0` → `2`), and includes a concise before/after migration snippet.
- **Tone and hygiene:** Plain, direct phrasing in standard `CHANGELOG.md` format, with no hype, filler, or internal commit noise.

**Optional checks before tagging**
- **Date to confirm (optional):** `2027-08-19` is about eight months ahead of today (`2026-12-26`) — verify it matches the actual tag date.
- **Comparison link (optional):** Add a `[4.0.0]` compare link at the bottom if the rest of `CHANGELOG.md` uses Keep a Changelog reference links.
- **Failure behavior for scripts (optional):** In `Breaking changes`, you could mention in a few words what happens if a script still passes `--no-color` (if it exits with an error) or runs on macOS 13; the entry is already clear without it. Note also that the `Fixed` exit-code change (`0` → `2`) is already safely inside a major version bump if any script relied on the buggy `0`.
